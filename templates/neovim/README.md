# Neovim

Generates `$XDG_CACHE_HOME/quickshell/nvim_theme.lua` with `vim.opt.background`, `vim.g.qs_colors`, and a `luna` colorscheme reload.

## Script Hook Consent

Includes an optional `hooks/reload.sh` script (`whenChanged: true`) that broadcasts `source nvim_theme.lua` to running Neovim RPC sockets under `/tmp/nvim.*` and `$XDG_RUNTIME_DIR/nvim.*`.

Script hooks are **disabled by default**. Enable **Allow hook scripts** in the Neovim card's **Configure** drawer (under **Theme Studio → App Templates**) if you want live reload for already-open Neovim windows.
