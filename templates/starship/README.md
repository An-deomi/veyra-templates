# Starship Prompt

Updates a managed `[palettes.quickshell]` block in `$XDG_CONFIG_HOME/starship/starship.toml` using **real hex colors** so prompts match your Veyra palette in any terminal emulator (not just Kitty).

## Generated Block

- Target: `$XDG_CONFIG_HOME/starship/starship.toml` (`mode: "block"`)
- Markers: `# >>> VEYRA starship BEGIN` / `# <<< VEYRA starship END`
- Ensure `palette = "quickshell"` is set in your `starship.toml` (and symlink `~/.config/starship.toml -> starship/starship.toml` if needed).

## Hooks & Security

**Zero shell hooks.** Preserves all surrounding user TOML lines and removes only the managed block on restore/uninstall.
