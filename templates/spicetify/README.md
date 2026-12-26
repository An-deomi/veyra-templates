# Spotify / Spicetify

Generates `color.ini` palettes for **Veyra-Pixel**, **Comfy**, **Colorful**, and **Marketplace** Spicetify themes (preserving file inodes) and refreshes Spicetify.

## Script Hook Consent

This template includes optional shell hooks (`hooks/refresh.sh` on `postApply` and `hooks/undo.sh` on `undo`) to call `spicetify refresh`/`apply` and reload a visible Spotify window on Hyprland.

Script hooks are **disabled by default**. Enable per-template script hook consent in Veyra Settings (or via `template_engine.py set-script-hooks spicetify true`) to run them automatically.
