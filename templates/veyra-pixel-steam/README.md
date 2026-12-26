# Steam (Veyra Pixel)

Veyra app-theming template for the [Veyra Pixel](https://github.com/An-deomi/veyra-pixel-steam) Millennium Steam theme. Automatically syncs Veyra's active dark/light palette to Steam without restarting.

## Prerequisites

1. Install [Millennium](https://steambrew.app/) and the [Veyra Pixel Steam theme](https://github.com/An-deomi/veyra-pixel-steam):
   ```bash
   git clone https://github.com/An-deomi/veyra-pixel-steam.git \
     ~/.local/share/Steam/millennium/themes/Veyra-Pixel
   ```
2. Open **Steam → Millennium → Themes → Veyra Pixel**, keep **Color Palette** on `Dark Blue (Default)`, switch **Live Wallpaper Sync** to **`On`**, and restart Steam once.

> **App detection:** Checks for both the `steam` binary **and** Millennium (`$XDG_CONFIG_HOME/millennium` or `$XDG_DATA_HOME/Steam/millennium/themes/Veyra-Pixel`) (`match: "all"`), so vanilla Steam installs without Millennium will not trigger a false positive.

## Install in Veyra

### One-click (recommended)
Open **Veyra Settings (`SUPER + Z`) → Theme Studio → App Templates → Community Template Catalog**, click **Browse Catalog**, click **Install** on **Steam (Veyra Pixel)**, then toggle it **On**.

### CLI alternative
```bash
python3 ~/.config/quickshell/Scripts/theme/template_catalog.py install veyra-pixel-steam
python3 ~/.config/quickshell/Scripts/theme/template_engine.py set-enabled veyra-pixel-steam true
python3 ~/.config/quickshell/Scripts/theme/template_engine.py apply --id veyra-pixel-steam
```

## What It Syncs

| Mode | Target Path | Behavior |
| :--- | :--- | :--- |
| `replace` | `$XDG_DATA_HOME/Steam/millennium/themes/Veyra-Pixel/css/colors.css` | Writes the full Veyra palette when the theme `css/` folder exists. |
| `block` | `$XDG_CONFIG_HOME/millennium/quick.css` | Updates a managed block between `/* >>> VEYRA-PIXEL COLORS BEGIN */` and `/* <<< VEYRA-PIXEL COLORS END */`, preserving all surrounding user CSS. |

This template uses ID `veyra-pixel-steam`, so it coexists cleanly with Veyra's built-in CEF `steam` template.

## Hooks & Security

**Zero shell hooks.** This template is pure declarative CSS rendering — no scripts are shipped or executed on install, apply, or undo.
