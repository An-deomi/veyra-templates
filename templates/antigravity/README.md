# Antigravity

Generates dark and light custom theme seeds for Antigravity at `~/.gemini/config/theme.json` and safely merges `userSettings.customThemeSeedsDark` and `userSettings.customThemeSeedsLight` into `~/.gemini/config/config.json`.

- Uses Veyra's native declarative `json_merge` and `json_restore` hooks (no shell scripts or `jq` required).
- Creates a one-time `~/.gemini/config/config.json.veyra-backup` before the first merge and restores it on undo/restore.
- Ported from [noctalia-dev/community-templates](https://github.com/noctalia-dev/community-templates/tree/main/antigravity).
