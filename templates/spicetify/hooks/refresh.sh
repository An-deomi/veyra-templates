#!/usr/bin/env bash
set -euo pipefail

find_spicetify() {
    if command -v spicetify >/dev/null 2>&1; then
        command -v spicetify
        return 0
    fi
    local local_bin="${VEYRA_HOME:-$HOME}/.spicetify/spicetify"
    if [[ -f "$local_bin" && -x "$local_bin" ]]; then
        printf '%s\n' "$local_bin"
        return 0
    fi
    return 1
}

reload_spotify_ui() {
    [[ "${VEYRA_LIVE_SESSION:-0}" == "1" ]] || return 0
    command -v hyprctl >/dev/null 2>&1 || return 0
    command -v python3 >/dev/null 2>&1 || return 0
    local spotify_class=""
    spotify_class="$(python3 - <<'PY'
import json, subprocess, sys
try:
    clients = subprocess.run(["hyprctl", "-j", "clients"], capture_output=True, text=True, timeout=5, check=False)
    active = subprocess.run(["hyprctl", "-j", "activeworkspace"], capture_output=True, text=True, timeout=5, check=False)
    if clients.returncode != 0 or active.returncode != 0:
        sys.exit(1)
    active_id = str(json.loads(active.stdout).get("id", ""))
    for c in json.loads(clients.stdout):
        cls = str(c.get("class", ""))
        if (
            cls.lower() == "spotify"
            and c.get("mapped", True)
            and not c.get("hidden", False)
            and str((c.get("workspace") or {}).get("id", "")) == active_id
        ):
            print(cls)
            sys.exit(0)
    sys.exit(1)
except Exception:
    sys.exit(1)
PY
    )" || return 0
    if [[ -n "$spotify_class" ]]; then
        hyprctl dispatch "hl.dsp.send_shortcut({ mods = 'CTRL + SHIFT', key = 'R', window = 'class:${spotify_class}' })" >/dev/null 2>&1 || true
    fi
}

SPICETIFY_BIN="$(find_spicetify || true)"
if [[ -z "$SPICETIFY_BIN" ]]; then
    echo "Spicetify not found; generated color.ini files are ready."
    exit 0
fi

if ! "$SPICETIFY_BIN" -q refresh --no-restart; then
    "$SPICETIFY_BIN" -q apply --no-restart
fi
reload_spotify_ui
