# lazygit

Renders `$XDG_CACHE_HOME/quickshell/app-themes/lazygit-theme.yml` and safely merges `gui.border`, `gui.nerdFontsVersion`, and `gui.theme` into `$XDG_CONFIG_HOME/lazygit/config.yml` without modifying unrelated settings.

## Hooks & Security

Uses Veyra's native declarative **`yaml_merge`** and **`yaml_restore`** hooks — **zero shell hooks**, no `LG_CONFIG_FILE` changes required, and creates a one-time `config.yml.veyra-backup` that is restored cleanly on disable/uninstall.
