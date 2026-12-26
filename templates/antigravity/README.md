# Antigravity

Generates dark and light custom theme seeds for Antigravity at `~/.gemini/config/theme.json` and safely merges `userSettings.customThemeSeedsDark` and `userSettings.customThemeSeedsLight` into `~/.gemini/config/config.json`.

- Uses Veyra's native declarative `json_merge` and `json_restore` hooks (no shell scripts or `jq` required).
- Creates a one-time `~/.gemini/config/config.json.veyra-backup` before the first merge and restores it on undo/restore.
- Includes `zero-g-preset.json`, an importable Theme Studio preset for the **Antigravity Zero-G** palette (`#141521` / `#1B1D2E` surfaces, `#0D0E17` crisp outline, `#4F8CFF` / `#38BDF8` / `#A78BFA` accents, `#F4EDE4` warm cream foreground). Import it via **Veyra Settings → Theme Studio → Editor & Presets → Import JSON** to pair your desktop and Pixel Ren companion with Antigravity.
- Original Veyra MIT template using native `surface`, `on_surface`, and `primary` dark/light tokens.
