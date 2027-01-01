#!/usr/bin/env bash
set -euo pipefail

[[ "${VEYRA_LIVE_SESSION:-0}" == "1" ]] || exit 0
command -v nvim >/dev/null 2>&1 || exit 0

theme_file="${XDG_CACHE_HOME:-${VEYRA_HOME:-$HOME}/.cache}/quickshell/nvim_theme.lua"
[[ -f "$theme_file" ]] || exit 0

escaped_theme="${theme_file//\'/\'\'}"
for dir in /tmp "${XDG_RUNTIME_DIR:-}"; do
    [[ -n "$dir" && -d "$dir" ]] || continue
    for entry in "$dir"/nvim.*; do
        [[ -e "$entry" ]] || continue
        sock=""
        if [[ -d "$entry" && -S "$entry/0" ]]; then
            sock="$entry/0"
        elif [[ -S "$entry" ]]; then
            sock="$entry"
        fi
        if [[ -n "$sock" && -O "$sock" ]]; then
            timeout 2 nvim --server "$sock" --remote-expr "execute('source ' . fnameescape('${escaped_theme}'))" >/dev/null 2>&1 || true
        fi
    done
done
