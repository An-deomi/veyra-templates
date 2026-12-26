# Veyra Templates

Official community app-theming template catalog for [Veyra v2](https://github.com/An-deomi/veyra-dotfiles).

Install directly from **Veyra Settings (`SUPER + Z`) → Theme Studio → App Templates → Community Template Catalog** (strictly on-demand, zero background polling), or copy any folder under `templates/` into `~/.local/share/veyra/templates/`.

## Available Templates

| ID | App | Category | Hooks | Guide |
| :--- | :--- | :--- | :--- | :--- |
| `antigravity` | Antigravity | `ai` | Declarative (`json_merge` / `json_restore`) | [README](templates/antigravity/README.md) |
| `btop` | btop | `system` | None (pure theme file) | [README](templates/btop/README.md) |
| `discord` | Discord / Vesktop | `chat` | None (Neo-Cartoon CSS theme) | [README](templates/discord/README.md) |
| `fastfetch` | Fastfetch | `system` | None (24-bit truecolor JSONC) | [README](templates/fastfetch/README.md) |
| `foot` | Foot Terminal | `terminal` | Declarative (`osc_pty_push`) | [README](templates/foot/README.md) |
| `lazygit` | lazygit | `terminal` | Declarative (`yaml_merge` / `yaml_restore`) | [README](templates/lazygit/README.md) |
| `neovim` | Neovim | `editor` | Script (`hooks/reload.sh` — consent required) | [README](templates/neovim/README.md) |
| `spicetify` | Spotify / Spicetify | `audio` | Script (`hooks/refresh.sh`, `hooks/undo.sh` — consent required) | [README](templates/spicetify/README.md) |
| `starship` | Starship Prompt | `terminal` | None (managed TOML block, hex colors) | [README](templates/starship/README.md) |
| `veyra-pixel-steam` | Steam (Veyra Pixel / Millennium) | `gaming` | None (pure CSS) | [README](templates/veyra-pixel-steam/README.md) |

## Contributing

Contributions are welcome! Follow these guidelines to keep the catalog clean, safe, and easy to review:

1. **One app per PR** under `templates/<id>/`.
2. **Folder layout:**
   ```text
   templates/<id>/
   ├── manifest.json     # required
   ├── README.md         # required (prerequisites, generated paths, hook notes)
   ├── <template files>  # referenced by manifest outputs[]
   └── hooks/            # optional executable scripts (only when declarative hooks cannot cover it)
   ```
3. **`manifest.json` rules:**
   - `"schemaVersion": 1`
   - `"id"` must match the folder name (`^[a-z0-9][a-z0-9_-]{0,80}$`).
   - Required non-empty fields: `name`, `version` (semver), `author`, `category`, `description`, `outputs`.
   - `"enabledByDefault": false` (never force-enable on install).
   - `category` must be one of: `ai`, `audio`, `browser`, `chat`, `compositor`, `editor`, `gaming`, `launcher`, `system`, `terminal`, `misc`.
   - Include `requires` (`paths`, `binaries`, `match: "any" | "all"`) so Settings Studio accurately shows **App detected** badges.
   - Forbidden keys: `applyScript`, `settingKey`, `untrustedImport`.
   - Package limits: max **64 files**, max **10 MiB per file**, and **no symlinks**.
4. **Hook policy:**
   - Strongly prefer safe built-in declarative hooks: `json_merge`, `json_restore`, `yaml_merge`, `yaml_restore`, `signal_process`, `osc_pty_push`, and `copy_files`.
   - Only use `type: "script"` when an external CLI reload is unavoidable. Scripts must be executable (`chmod +x`), minimal, and self-contained — Veyra keeps them **disabled by default** behind a per-template user consent toggle.
5. **Test locally before opening a PR:**
   ```bash
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . list
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . install <id>
   python3 ~/.config/quickshell/Scripts/theme/template_catalog.py --local-repo . uninstall <id>
   ```
6. **Regenerate and validate `registry.json`** (do not edit `registry.json` by hand — CI enforces `--check`):
   ```bash
   python3 scripts/build_registry.py
   python3 scripts/build_registry.py --check
   ```
7. **Screenshots:** Include both **dark** and **light** screenshots in your PR description showing the themed app.

## Veyra Ecosystem

| Repository | Purpose |
| :--- | :--- |
| [**veyra-dotfiles**](https://github.com/An-deomi/veyra-dotfiles) | Veyra v2 Hyprland + Quickshell shell & dotfiles |
| [**veyra-plugins**](https://github.com/An-deomi/veyra-plugins) | On-demand community desktop widget plugins |
| [**veyra-templates**](https://github.com/An-deomi/veyra-templates) | On-demand community app-theming templates |
| [**veyra-pixel-steam**](https://github.com/An-deomi/veyra-pixel-steam) | Standalone indie-pixel Steam theme for Millennium |
| [**veyra-pixel-cursors**](https://github.com/An-deomi/veyra-pixel-cursors) | Matching pixel-art Xcursor & Hyprcursor theme |
| [**rishot**](https://github.com/An-deomi/rishot) | Veyra-themed screenshot annotation tool (`SHIFT + Print`) |
