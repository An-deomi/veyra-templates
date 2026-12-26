#!/usr/bin/env python3
"""Validate templates/ manifests and generate registry.json for An-deomi/veyra-templates."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = REPO_ROOT / "templates"
REGISTRY_PATH = REPO_ROOT / "registry.json"
REPO_SLUG = "An-deomi/veyra-templates"
SCHEMA_VERSION = 1

SAFE_ID_RE = re.compile(r"[a-z0-9][a-z0-9_-]{0,80}")
SEMVER_RE = re.compile(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?")

ALLOWED_CATEGORIES: tuple[str, ...] = (
    "ai",
    "audio",
    "browser",
    "chat",
    "compositor",
    "editor",
    "gaming",
    "launcher",
    "system",
    "terminal",
    "misc",
)
ALLOWED_CATEGORY_SET = set(ALLOWED_CATEGORIES)
HOOK_PHASES: tuple[str, ...] = ("postInstall", "postApply", "undo")
ALLOWED_HOOK_TYPES = {
    "json_merge",
    "json_restore",
    "yaml_merge",
    "yaml_restore",
    "signal_process",
    "osc_pty_push",
    "copy_files",
    "script",
}
FORBIDDEN_KEYS = {"applyScript", "settingKey", "untrustedImport"}

MAX_FILES_PER_TEMPLATE = 64
MAX_FILE_BYTES = 10 * 1024 * 1024
IGNORED_PARTS = {".git", "__pycache__", ".DS_Store"}


class ValidationError(ValueError):
    pass


def _validate_relative_path(rel_value: Any, ctx: str) -> Path:
    if not isinstance(rel_value, str) or not rel_value:
        raise ValidationError(f"{ctx}: invalid relative path {rel_value!r}")
    if "\x00" in rel_value or "\\" in rel_value or rel_value.startswith("/"):
        raise ValidationError(f"{ctx}: unsafe path rejected {rel_value!r}")
    parts = rel_value.split("/")
    if ":" in parts[0]:
        raise ValidationError(f"{ctx}: unsafe path prefix {rel_value!r}")
    for part in parts:
        if part in ("", ".", ".."):
            raise ValidationError(f"{ctx}: unsafe path segment in {rel_value!r}")
    return Path(*parts)


def _resolve_safe_file(folder: Path, rel_value: Any, ctx: str, *, allow_dir: bool = False) -> Path:
    rel = _validate_relative_path(rel_value, ctx)
    root = folder.resolve(strict=True)
    cur = root
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            raise ValidationError(f"{ctx}: symlink rejected in path {rel_value!r}")
    resolved = cur.resolve(strict=False)
    if not resolved.is_relative_to(root) or resolved == root:
        raise ValidationError(f"{ctx}: path escapes template folder: {rel_value!r}")
    if allow_dir:
        if not resolved.exists():
            raise ValidationError(f"{ctx}: missing path {rel_value!r}")
    elif not resolved.is_file():
        raise ValidationError(f"{ctx}: missing file {rel_value!r}")
    return resolved


def _require_nonempty_str(manifest: dict[str, Any], key: str, tid: str) -> str:
    val = manifest.get(key)
    if not isinstance(val, str) or not val.strip():
        raise ValidationError(f"{tid}: missing or empty required string '{key}'")
    return val.strip()


def _validate_requires(raw: Any, tid: str) -> dict[str, Any] | None:
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise ValidationError(f"{tid}: 'requires' must be an object")
    paths = raw.get("paths", [])
    binaries = raw.get("binaries", [])
    match = raw.get("match", "any")
    if not isinstance(paths, list) or not all(isinstance(p, str) and p.strip() for p in paths):
        raise ValidationError(f"{tid}: 'requires.paths' must be an array of non-empty strings")
    if not isinstance(binaries, list) or not all(isinstance(b, str) and b.strip() for b in binaries):
        raise ValidationError(f"{tid}: 'requires.binaries' must be an array of non-empty strings")
    if match not in {"any", "all"}:
        raise ValidationError(f"{tid}: 'requires.match' must be 'any' or 'all'")
    clean_paths = [p.strip() for p in paths]
    clean_bins = [b.strip() for b in binaries]
    if not clean_paths and not clean_bins:
        return None
    return {"paths": clean_paths, "binaries": clean_bins, "match": match}


def _validate_hooks(raw: Any, folder: Path, tid: str) -> tuple[bool, set[str]]:
    has_scripts = False
    script_paths: set[str] = set()
    if raw is None:
        return has_scripts, script_paths
    if not isinstance(raw, dict):
        raise ValidationError(f"{tid}: 'hooks' must be an object")
    unknown_phases = set(raw.keys()) - set(HOOK_PHASES)
    if unknown_phases:
        raise ValidationError(f"{tid}: unknown hook phase(s): {sorted(unknown_phases)}")
    for phase in HOOK_PHASES:
        items = raw.get(phase, [])
        if not isinstance(items, list):
            raise ValidationError(f"{tid}: hooks.{phase} must be an array")
        for idx, item in enumerate(items):
            ctx = f"{tid}: hooks.{phase}[{idx}]"
            if not isinstance(item, dict):
                raise ValidationError(f"{ctx} must be an object")
            kind = item.get("type")
            if kind not in ALLOWED_HOOK_TYPES:
                raise ValidationError(f"{ctx}: unsupported hook type {kind!r}")
            if kind == "script":
                rel_str = item.get("path")
                script_file = _resolve_safe_file(folder, rel_str, ctx)
                if not os.access(script_file, os.X_OK):
                    raise ValidationError(f"{ctx}: script {rel_str!r} must be executable (+x)")
                if "timeout" in item:
                    t = item["timeout"]
                    if not isinstance(t, int) or isinstance(t, bool) or not (1 <= t <= 120):
                        raise ValidationError(f"{ctx}: timeout must be an int between 1 and 120")
                has_scripts = True
                script_paths.add(_validate_relative_path(rel_str, ctx).as_posix())
            elif kind == "json_merge":
                for field in ("source", "target", "section"):
                    if not isinstance(item.get(field), str) or not item[field].strip():
                        raise ValidationError(f"{ctx}: '{field}' must be a non-empty string")
                keys = item.get("keys")
                if not isinstance(keys, list) or not keys or not all(isinstance(k, str) and k.strip() for k in keys):
                    raise ValidationError(f"{ctx}: 'keys' must be a non-empty array of strings")
            elif kind == "json_restore":
                if not isinstance(item.get("target"), str) or not item["target"].strip():
                    raise ValidationError(f"{ctx}: 'target' must be a non-empty string")
            elif kind == "yaml_merge":
                for field in ("source", "target", "section"):
                    if not isinstance(item.get(field), str) or not item[field].strip():
                        raise ValidationError(f"{ctx}: '{field}' must be a non-empty string")
                keys = item.get("keys")
                if not isinstance(keys, list) or not keys or not all(isinstance(k, str) and k.strip() for k in keys):
                    raise ValidationError(f"{ctx}: 'keys' must be a non-empty array of strings")
            elif kind == "yaml_restore":
                if not isinstance(item.get("target"), str) or not item["target"].strip():
                    raise ValidationError(f"{ctx}: 'target' must be a non-empty string")
            elif kind == "signal_process":
                proc = item.get("process")
                if not isinstance(proc, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,32}", proc):
                    raise ValidationError(f"{ctx}: invalid 'process' {proc!r}")
                sig = item.get("signal", "SIGUSR1")
                if sig not in {"SIGUSR1", "SIGUSR2", "SIGHUP"}:
                    raise ValidationError(f"{ctx}: invalid 'signal' {sig!r}")
            elif kind == "osc_pty_push":
                procs = item.get("processes")
                if not isinstance(procs, list) or not procs or not all(isinstance(p, str) and p.strip() for p in procs):
                    raise ValidationError(f"{ctx}: 'processes' must be a non-empty array of strings")
                if not isinstance(item.get("source"), str) or not item["source"].strip():
                    raise ValidationError(f"{ctx}: 'source' must be a non-empty string")
            elif kind == "copy_files":
                _resolve_safe_file(folder, item.get("from"), ctx, allow_dir=True)
                if not isinstance(item.get("to"), str) or not item["to"].strip():
                    raise ValidationError(f"{ctx}: 'to' must be a non-empty string")
    return has_scripts, script_paths


def _scan_files_and_executables(folder: Path, tid: str, script_paths: set[str]) -> tuple[list[str], list[str]]:
    files: list[str] = []
    executables: set[str] = set(script_paths)
    root = folder.resolve(strict=True)
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        base = Path(dirpath)
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_PARTS)
        for dname in list(dirnames):
            if (base / dname).is_symlink():
                raise ValidationError(f"{tid}: symlink directory rejected: {(base / dname).relative_to(root)}")
        for fname in sorted(filenames):
            if fname in IGNORED_PARTS:
                continue
            fpath = base / fname
            rel = fpath.relative_to(root).as_posix()
            if fpath.is_symlink():
                raise ValidationError(f"{tid}: symlink file rejected: {rel}")
            if not fpath.is_file():
                continue
            stat = fpath.stat()
            if stat.st_size > MAX_FILE_BYTES:
                raise ValidationError(f"{tid}: file exceeds size limit ({MAX_FILE_BYTES} bytes): {rel}")
            files.append(rel)
            is_exec_bit = bool(stat.st_mode & 0o111)
            with fpath.open("rb") as handle:
                prefix = handle.read(4)
            if is_exec_bit or prefix.startswith(b"\x7fELF") or prefix.startswith(b"#!"):
                executables.add(rel)
    if len(files) > MAX_FILES_PER_TEMPLATE:
        raise ValidationError(f"{tid}: exceeds maximum file count ({MAX_FILES_PER_TEMPLATE})")
    files.sort()
    if "manifest.json" not in files:
        raise ValidationError(f"{tid}: missing manifest.json")
    return files, sorted(executables)


def validate_template_folder(folder: Path) -> dict[str, Any]:
    tid = folder.name
    if not SAFE_ID_RE.fullmatch(tid):
        raise ValidationError(f"{tid}: invalid template folder id")
    manifest_path = folder / "manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise ValidationError(f"{tid}: missing manifest.json")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValidationError(f"{tid}: unreadable manifest.json: {exc}") from exc
    if not isinstance(manifest, dict):
        raise ValidationError(f"{tid}: manifest.json root must be an object")

    if manifest.get("id") != tid:
        raise ValidationError(f"{tid}: manifest id {manifest.get('id')!r} does not match folder name")
    for forbidden in FORBIDDEN_KEYS:
        if forbidden in manifest:
            raise ValidationError(f"{tid}: forbidden key '{forbidden}' in catalog manifest")
    if manifest.get("enabledByDefault", False) is not False:
        raise ValidationError(f"{tid}: 'enabledByDefault' must be false in catalog manifests")

    name = _require_nonempty_str(manifest, "name", tid)
    version = _require_nonempty_str(manifest, "version", tid)
    if not SEMVER_RE.fullmatch(version):
        raise ValidationError(f"{tid}: invalid semver version {version!r}")
    author = _require_nonempty_str(manifest, "author", tid)
    category = _require_nonempty_str(manifest, "category", tid)
    if category not in ALLOWED_CATEGORY_SET:
        raise ValidationError(
            f"{tid}: invalid category {category!r}; allowed: {', '.join(ALLOWED_CATEGORIES)}"
        )
    description = _require_nonempty_str(manifest, "description", tid)
    icon = str(manifest.get("icon") or "pixel-palette").strip() or "pixel-palette"

    outputs = manifest.get("outputs")
    if not isinstance(outputs, list) or not outputs:
        raise ValidationError(f"{tid}: 'outputs' must be a non-empty array")
    for idx, out in enumerate(outputs):
        ctx = f"{tid}: outputs[{idx}]"
        if not isinstance(out, dict):
            raise ValidationError(f"{ctx} must be an object")
        target = out.get("target")
        if not isinstance(target, str) or not target.strip():
            raise ValidationError(f"{ctx}: 'target' must be a non-empty string")
        mode = str(out.get("mode") or "replace").strip().lower()
        if mode not in {"replace", "block"}:
            raise ValidationError(f"{ctx}: invalid mode {mode!r}")
        src = out.get("source")
        if isinstance(src, str):
            _resolve_safe_file(folder, src, ctx)
        elif isinstance(src, dict) and src:
            valid_modes = {"dark", "light", "default"}
            if not set(src.keys()).issubset(valid_modes):
                raise ValidationError(f"{ctx}: invalid source mode keys {sorted(src.keys())}")
            for m_key, m_val in src.items():
                _resolve_safe_file(folder, m_val, f"{ctx}.source.{m_key}")
        else:
            raise ValidationError(f"{ctx}: 'source' must be a relative path string or {{dark,light,default}} object")

    requires = _validate_requires(manifest.get("requires"), tid)
    has_scripts, script_paths = _validate_hooks(manifest.get("hooks"), folder, tid)
    files, executables = _scan_files_and_executables(folder, tid, script_paths)

    entry: dict[str, Any] = {
        "id": tid,
        "name": name,
        "version": version,
        "author": author,
        "category": category,
        "description": description,
        "icon": icon,
    }
    if requires is not None:
        entry["requires"] = requires
    entry["hasScriptHooks"] = has_scripts
    entry["path"] = f"templates/{tid}"
    entry["files"] = files
    if executables:
        entry["executables"] = executables
    return entry


def build_registry() -> dict[str, Any]:
    if not TEMPLATES_DIR.is_dir():
        raise ValidationError(f"Missing templates directory: {TEMPLATES_DIR}")
    entries: list[dict[str, Any]] = []
    for folder in sorted(TEMPLATES_DIR.iterdir(), key=lambda p: p.name):
        if folder.name.startswith("."):
            continue
        if folder.is_symlink() or not folder.is_dir():
            raise ValidationError(f"Unexpected non-directory entry in templates/: {folder.name}")
        entries.append(validate_template_folder(folder))
    return {
        "schemaVersion": SCHEMA_VERSION,
        "repo": REPO_SLUG,
        "templates": entries,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate manifests and ensure registry.json is up to date")
    args = parser.parse_args(argv)
    try:
        registry = build_registry()
    except ValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    rendered = json.dumps(registry, indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if not REGISTRY_PATH.is_file():
            print("ERROR: registry.json does not exist. Run scripts/build_registry.py.", file=sys.stderr)
            return 1
        current = REGISTRY_PATH.read_text(encoding="utf-8")
        if current != rendered:
            print("ERROR: registry.json is out of date. Run scripts/build_registry.py.", file=sys.stderr)
            return 1
        print(f"OK: {len(registry['templates'])} template(s) validated and registry.json is up to date.")
        return 0

    REGISTRY_PATH.write_text(rendered, encoding="utf-8")
    print(f"Wrote {REGISTRY_PATH} ({len(registry['templates'])} template(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
