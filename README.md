<div align="center">

# Veyra Templates

Official on-demand community app-theming catalog for [Veyra](https://github.com/An-deomi/veyra-dotfiles).

![Templates 10](https://img.shields.io/badge/Templates-10-58a6ff?style=flat-square&labelColor=181c28)
![Hooks Declarative-First](https://img.shields.io/badge/Hooks-Declarative--First-4ee2c0?style=flat-square&labelColor=181c28)
![Catalog On-Demand](https://img.shields.io/badge/Catalog-On--Demand-58a6ff?style=flat-square&labelColor=181c28)
[![License: MIT](https://img.shields.io/badge/License-MIT-4ee2c0?style=flat-square&labelColor=181c28)](LICENSE)

[Install](#install) · [Templates](#available-templates) · [Contributing](#contributing) · [Ecosystem](#veyra-ecosystem)

</div>

## Install

- **From Settings:** Open **Veyra Settings (`SUPER + Z`) → Theme Studio → App Templates → Catalog** (strictly on-demand, zero background polling).
- **Manual:** Copy any folder under `templates/<id>/` into `~/.local/share/veyra/templates/`.

## Available Templates

| ID | App | Version | Category | Hooks | Guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `antigravity` | Antigravity | `1.1.0` | `ai` | Declarative (`json_merge` / `json_restore`) | [README](templates/antigravity/README.md) |
| `btop` | btop | `1.0.0` | `system` | None (pure theme file) | [README](templates/btop/README.md) |
| `discord` | Discord / Vesktop | `2.1.0` | `chat` | None (pure CSS) | [README](templates/discord/README.md) |
| `fastfetch` | Fastfetch | `1.0.0` | `system` | None (24-bit JSONC) | [README](templates/fastfetch/README.md) |
| `foot` | Foot Terminal | `1.1.0` | `terminal` | Declarative (`osc_pty_push`) | [README](templates/foot/README.md) |
| `lazygit` | lazygit | `1.0.0` | `terminal` | Declarative (`yaml_merge` / `yaml_restore`) | [README](templates/lazygit/README.md) |
| `neovim` | Neovim | `1.0.0` | `editor` | Script (`hooks/reload.sh` — consent) | [README](templates/neovim/README.md) |
| `spicetify` | Spotify / Spicetify | `1.1.0` | `audio` | Script (`hooks/refresh.sh`, `hooks/undo.sh` — consent) | [README](templates/spicetify/README.md) |
| `starship` | Starship Prompt | `1.0.0` | `terminal` | None (managed TOML block) | [README](templates/starship/README.md) |
| `veyra-pixel-steam` | Steam (Veyra Pixel) | `1.0.0` | `gaming` | None (pure CSS) | [README](templates/veyra-pixel-steam/README.md) |

## Contributing

1. **One app per PR** under `templates/<id>/` with `manifest.json`, `README.md`, template files referenced by `outputs[]`, and optional `hooks/`.
2. **`manifest.json` rules:** `"schemaVersion": 1`, `"id"` matching the folder name (`^[a-z0-9][a-z0-9_-]{0,80}$`), `"enabledByDefault": false`, non-empty `name`/`version` (semver)/`author`/`category`/`description`/`outputs`, and `requires` for **App detected** badges.
3. **Allowed categories & limits:** `ai`, `audio`, `browser`, `chat`, `compositor`, `editor`, `gaming`, `launcher`, `system`, `terminal`, `misc`; forbidden keys `applyScript`/`settingKey`/`untrustedImport`; max **64 files**, **10 MiB/file**, **no symlinks**.
4. **Declarative-first hooks:** Prefer `json_merge`, `json_restore`, `yaml_merge`, `yaml_restore`, `signal_process`, `osc_pty_push`, and `copy_files`; reserve executable `type: "script"` hooks for unavoidable reloads (kept off by default behind user consent).
5. **Test locally:**
   ```bash
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . list
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . install <id>
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . uninstall <id>
   ```
6. **Rebuild & validate `registry.json`** (never edit by hand — CI runs `--check`):
   ```bash
   python3 scripts/build_registry.py
   python3 scripts/build_registry.py --check
   ```
7. **Screenshots:** Include **dark + light** screenshots of the themed app in your PR description.

## Veyra Ecosystem

| Repository | Description |
| :--- | :--- |
| [veyra-dotfiles](https://github.com/An-deomi/veyra-dotfiles) | Hyprland (Lua) + Quickshell desktop shell & live-themed dotfiles |
| [veyra-plugins](https://github.com/An-deomi/veyra-plugins) | On-demand community desktop widget plugins (9 plugins) |
| **[veyra-templates](https://github.com/An-deomi/veyra-templates)** | **On-demand community app-theming templates (10 templates)** |
| [veyra-pixel-steam](https://github.com/An-deomi/veyra-pixel-steam) | Standalone indie-pixel Steam theme for Millennium |
| [veyra-pixel-cursors](https://github.com/An-deomi/veyra-pixel-cursors) | Animated pixel-art Hyprcursor & XCursor theme (17 shapes, Light & Dark) |
| [rishot](https://github.com/An-deomi/rishot) | Veyra-themed screenshot annotation tool (`SHIFT + Print`) |

## License

MIT License — see [LICENSE](LICENSE).
