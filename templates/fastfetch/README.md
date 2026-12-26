# Fastfetch

Renders Veyra's pixel-cat Fastfetch layout using exact 24-bit truecolor ANSI sequences (`38;2;R;G;B`) so accents match your active palette in any terminal emulator.

## Outputs

- `$XDG_CONFIG_HOME/fastfetch/config.jsonc`
- `$XDG_CONFIG_HOME/fastfetch/themes/veyra.jsonc`

Uses `~/.config/fastfetch/cat.txt` when present (shipped with `veyra-dotfiles`).

## Hooks & Security

**Zero shell hooks.** Pure declarative JSONC rendering.
