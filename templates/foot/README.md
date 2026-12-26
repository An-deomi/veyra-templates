# Foot Terminal

Generates `$XDG_CONFIG_HOME/foot/themes/noctalia` with a harmonized 16-color ANSI palette plus Veyra accent slots (`16`, `17`, `74`, `179`, `244`).

## Setup

Include the generated theme in `~/.config/foot/foot.ini`:

```ini
[main]
include=~/.config/foot/themes/noctalia
```

## Hooks & Security

Uses Veyra's native declarative **`osc_pty_push`** hook (`processes: ["foot", "footclient"]`, `whenChanged: true`) to recolor already-open Foot windows live — **zero shell hooks**.
