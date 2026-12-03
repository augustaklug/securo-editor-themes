"""Writes securo-plugin.json from each editor theme's own palette.

PALETTES holds the colors as their authors published them. Securo asks more
of a theme than an editor does (text at 4.5:1, see READABLE_PAIRS in its
backend), so `theme_colors` moves a color's lightness, keeping its hue and
chroma, wherever the original doesn't reach that. `adjustments()` lists every
color that moved, and running this file rewrites the table of them in DETALHES.md.

Run `python build.py` after changing a palette; tests/test_manifest.py fails
if the manifest on disk is not what this file writes.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).parent
RADIUS = 0.375
TEXT, MARK = 4.6, 3.05  # contrast asked of text and of chart marks, a little above 4.5 and 3 for rounding


def _linear(value: int) -> float:
    c = value / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def to_oklch(color: str) -> tuple[float, float, float]:
    n = int(color[1:], 16)
    r, g, b = _linear(n >> 16 & 255), _linear(n >> 8 & 255), _linear(n & 255)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b2 = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, math.hypot(a, b2), math.degrees(math.atan2(b2, a)) % 360


def oklch(lightness: float, chroma: float, hue: float) -> str:
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    linear = (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )
    channels = []
    for value in linear:
        value = min(1.0, max(0.0, value))
        value = 12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055
        channels.append(round(value * 255))
    return "#%02X%02X%02X" % tuple(channels)


def luminance(color: str) -> float:
    n = int(color[1:], 16)

    def channel(value: int) -> float:
        c = value / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(n >> 16 & 255) + 0.7152 * channel(n >> 8 & 255) + 0.0722 * channel(n & 255)


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def readable(color: str, grounds: list[str], need: float, dark: bool) -> str:
    """`color`, moved away from the grounds in lightness only until it reaches `need` on each."""
    lightness, chroma, hue = to_oklch(color)
    step = 0.01 if dark else -0.01
    while not all(contrast(color, ground) >= need for ground in grounds) and 0.02 < lightness < 0.98:
        lightness += step
        color = oklch(lightness, chroma, hue)
    return color


# Per theme: its name, the names of its light and dark variants, and each one's palette.
# bg: the page; card: raised surfaces; fg: text; mfg: the editor's comment color, Securo's secondary text;
# pri/pfg: the accent and the text on it; inc/exp: money in and out; ch: chart series, in order.
PALETTES: dict[str, dict] = {
    # Primer primitives 7.15.0 (github.com/primer/primitives).
    "github": {
        "name": "GitHub", "variants": ("Light", "Dark"),
        "light": dict(bg="#F6F8FA", card="#FFFFFF", fg="#1F2328", muted="#EAEEF2", mfg="#656D76", border="#D0D7DE",
                      pri="#0969DA", pfg="#FFFFFF", inc="#1A7F37", exp="#CF222E",
                      ch=["#0969DA", "#BC4C00", "#8250DF", "#1A7F37", "#BF3989", "#9A6700", "#1B7C83", "#CF222E", "#54AEFF", "#4AC26B", "#C297FF", "#FA4549"]),
        "dark": dict(bg="#0D1117", card="#161B22", fg="#E6EDF3", muted="#21262D", mfg="#8B949E", border="#30363D",
                     pri="#58A6FF", pfg="#0D1117", inc="#3FB950", exp="#F85149",
                     ch=["#58A6FF", "#FFA657", "#BC8CFF", "#3FB950", "#F778BA", "#D29922", "#39C5CF", "#F85149", "#79C0FF", "#56D364", "#D2A8FF", "#E3B341"]),
    },
    # Atom's One Light and One Dark (atom/one-light-syntax, atom/atom packages/one-dark-syntax).
    "one": {
        "name": "One", "variants": ("One Light", "One Dark"),
        "light": dict(bg="#F0F0F1", card="#FAFAFA", fg="#383A42", muted="#E5E5E6", mfg="#A0A1A7", border="#DBDBDC",
                      pri="#4078F2", pfg="#FFFFFF", inc="#50A14F", exp="#E45649",
                      ch=["#4078F2", "#A626A4", "#C18401", "#0184BC", "#E45649", "#50A14F", "#986801", "#CA1243"]),
        "dark": dict(bg="#21252B", card="#282C34", fg="#ABB2BF", muted="#2D323C", mfg="#5C6370", border="#3E4451",
                     pri="#61AFEF", pfg="#21252B", inc="#98C379", exp="#E06C75",
                     ch=["#61AFEF", "#C678DD", "#E5C07B", "#56B6C2", "#E06C75", "#98C379", "#D19A66", "#BE5046"]),
    },
    # Monokai by Wimer Hazenberg. Dark: the classic palette, surfaces as in the VS Code port.
    # Light: not an official theme. The same six hues on a warm paper ground chosen here.
    "monokai": {
        "name": "Monokai", "variants": ("Monokai claro", "Monokai"),
        "light": dict(bg="#F4F3EC", card="#FCFBF6", fg="#272822", muted="#EAE9DF", mfg="#75715E", border="#DAD9CC",
                      pri="#66D9EF", pfg="#FFFFFF", inc="#A6E22E", exp="#F92672",
                      ch=["#66D9EF", "#FD971F", "#AE81FF", "#E6DB74", "#A6E22E", "#F92672"]),
        "dark": dict(bg="#1E1F1C", card="#272822", fg="#F8F8F2", muted="#3E3D32", mfg="#75715E", border="#49483E",
                     pri="#66D9EF", pfg="#1E1F1C", inc="#A6E22E", exp="#F92672",
                     ch=["#66D9EF", "#FD971F", "#AE81FF", "#E6DB74", "#A6E22E", "#F92672"]),
    },
    # Solarized by Ethan Schoonover. muted and border are steps between its base tones.
    "solarized": {
        "name": "Solarized", "variants": ("Light", "Dark"),
        "light": dict(bg="#EEE8D5", card="#FDF6E3", fg="#073642", muted="#E4DDC8", mfg="#586E75", border="#D6CFBA",
                      pri="#268BD2", pfg="#FFFFFF", inc="#859900", exp="#DC322F",
                      ch=["#268BD2", "#CB4B16", "#6C71C4", "#2AA198", "#D33682", "#B58900", "#859900", "#DC322F"]),
        "dark": dict(bg="#002B36", card="#073642", fg="#EEE8D5", muted="#0B4250", mfg="#93A1A1", border="#164E5C",
                     pri="#268BD2", pfg="#002B36", inc="#859900", exp="#DC322F",
                     ch=["#268BD2", "#CB4B16", "#6C71C4", "#2AA198", "#D33682", "#B58900", "#859900", "#DC322F"]),
    },
    # Dracula and its light theme, Alucard (draculatheme.com/spec). Alucard's page ground, muted and border are tints of its background.
    "dracula": {
        "name": "Dracula", "variants": ("Alucard", "Dracula"),
        "light": dict(bg="#F5F1E1", card="#FFFBEB", fg="#1F1F1F", muted="#ECE7D5", mfg="#6C664B", border="#DDD8C3",
                      pri="#644AC9", pfg="#FFFFFF", inc="#14710A", exp="#CB3A2A",
                      ch=["#644AC9", "#036A96", "#A34D14", "#A3144D", "#14710A", "#846E15", "#CB3A2A"]),
        "dark": dict(bg="#21222C", card="#282A36", fg="#F8F8F2", muted="#343746", mfg="#6272A4", border="#44475A",
                     pri="#BD93F9", pfg="#21222C", inc="#50FA7B", exp="#FF5555",
                     ch=["#BD93F9", "#8BE9FD", "#FFB86C", "#FF79C6", "#50FA7B", "#F1FA8C", "#FF5555"]),
    },
    # Nord by Sven Greb: Snow Storm as the light ground, Polar Night as the dark.
    "nord": {
        "name": "Nord", "variants": ("Snow Storm", "Polar Night"),
        "light": dict(bg="#ECEFF4", card="#F8F9FB", fg="#2E3440", muted="#E5E9F0", mfg="#4C566A", border="#D8DEE9",
                      pri="#5E81AC", pfg="#FFFFFF", inc="#A3BE8C", exp="#BF616A",
                      ch=["#5E81AC", "#D08770", "#B48EAD", "#8FBCBB", "#BF616A", "#EBCB8B", "#A3BE8C", "#81A1C1", "#88C0D0"]),
        "dark": dict(bg="#2E3440", card="#3B4252", fg="#ECEFF4", muted="#434C5E", mfg="#D8DEE9", border="#4C566A",
                     pri="#88C0D0", pfg="#2E3440", inc="#A3BE8C", exp="#BF616A",
                     ch=["#88C0D0", "#D08770", "#B48EAD", "#8FBCBB", "#BF616A", "#EBCB8B", "#A3BE8C", "#81A1C1", "#5E81AC"]),
    },
    # Gruvbox by Pavel Pertsev: soft light ground, hard dark ground.
    "gruvbox": {
        "name": "Gruvbox", "variants": ("Light", "Dark"),
        "light": dict(bg="#F2E5BC", card="#FBF1C7", fg="#3C3836", muted="#EBDBB2", mfg="#665C54", border="#D5C4A1",
                      pri="#AF3A03", pfg="#FBF1C7", inc="#79740E", exp="#9D0006",
                      ch=["#AF3A03", "#076678", "#8F3F71", "#427B58", "#B57614", "#79740E", "#9D0006", "#D65D0E", "#458588", "#B16286", "#689D6A", "#D79921"]),
        "dark": dict(bg="#1D2021", card="#282828", fg="#EBDBB2", muted="#3C3836", mfg="#A89984", border="#504945",
                     pri="#FE8019", pfg="#1D2021", inc="#B8BB26", exp="#FB4934",
                     ch=["#FE8019", "#83A598", "#D3869B", "#8EC07C", "#FABD2F", "#B8BB26", "#FB4934", "#D65D0E", "#458588", "#B16286", "#689D6A", "#D79921"]),
    },
    # Tokyo Night by Enkia (Night) and Folke Lemaitre's tokyonight.nvim (Day).
    "tokyo-night": {
        "name": "Tokyo Night", "variants": ("Day", "Night"),
        "light": dict(bg="#E1E2E7", card="#EDEEF2", fg="#3760BF", muted="#D5D6DB", mfg="#6172B0", border="#C4C8DA",
                      pri="#2E7DE9", pfg="#FFFFFF", inc="#587539", exp="#F52A65",
                      ch=["#2E7DE9", "#B15C00", "#9854F1", "#118C74", "#F52A65", "#8C6C3E", "#007197", "#587539", "#7847BD", "#C64343", "#188092"]),
        "dark": dict(bg="#16161E", card="#1A1B26", fg="#C0CAF5", muted="#292E42", mfg="#565F89", border="#414868",
                     pri="#7AA2F7", pfg="#16161E", inc="#9ECE6A", exp="#F7768E",
                     ch=["#7AA2F7", "#FF9E64", "#BB9AF7", "#73DACA", "#F7768E", "#E0AF68", "#7DCFFF", "#9ECE6A", "#2AC3DE", "#DB4B4B", "#B4F9F8", "#CFC9C2"]),
    },
    # Catppuccin: Latte and Mocha (github.com/catppuccin/palette).
    "catppuccin": {
        "name": "Catppuccin", "variants": ("Latte", "Mocha"),
        "light": dict(bg="#E6E9EF", card="#EFF1F5", fg="#4C4F69", muted="#DCE0E8", mfg="#6C6F85", border="#CCD0DA",
                      pri="#8839EF", pfg="#FFFFFF", inc="#40A02B", exp="#D20F39",
                      ch=["#8839EF", "#FE640B", "#179299", "#EA76CB", "#1E66F5", "#DF8E1D", "#40A02B", "#D20F39", "#209FB5", "#7287FD", "#E64553", "#DD7878"]),
        "dark": dict(bg="#181825", card="#1E1E2E", fg="#CDD6F4", muted="#313244", mfg="#A6ADC8", border="#45475A",
                     pri="#CBA6F7", pfg="#181825", inc="#A6E3A1", exp="#F38BA8",
                     ch=["#CBA6F7", "#FAB387", "#94E2D5", "#F5C2E7", "#89B4FA", "#F9E2AF", "#A6E3A1", "#F38BA8", "#74C7EC", "#B4BEFE", "#EBA0AC", "#89DCEB"]),
    },
    # Rosé Pine: Dawn and Moon (github.com/rose-pine/palette 4.0.1; borders are its "highlight med").
    "rose-pine": {
        "name": "Rosé Pine", "variants": ("Dawn", "Moon"),
        "light": dict(bg="#FAF4ED", card="#FFFAF3", fg="#464261", muted="#F2E9E1", mfg="#797593", border="#DFDAD9",
                      pri="#907AA9", pfg="#FFFFFF", inc="#56949F", exp="#B4637A",
                      ch=["#907AA9", "#EA9D34", "#56949F", "#B4637A", "#286983", "#D7827E"]),
        "dark": dict(bg="#232136", card="#2A273F", fg="#E0DEF4", muted="#393552", mfg="#908CAA", border="#44415A",
                     pri="#C4A7E7", pfg="#232136", inc="#9CCFD8", exp="#EB6F92",
                     ch=["#C4A7E7", "#F6C177", "#9CCFD8", "#EB6F92", "#3E8FB0", "#EA9A97"]),
    },
    # Everforest by sainnhe, medium contrast (palette.md).
    "everforest": {
        "name": "Everforest", "variants": ("Light", "Dark"),
        "light": dict(bg="#EFEBD4", card="#FDF6E3", fg="#5C6A72", muted="#E6E2CC", mfg="#829181", border="#E0DCC7",
                      pri="#35A77C", pfg="#FFFFFF", inc="#8DA101", exp="#F85552",
                      ch=["#35A77C", "#F57D26", "#DF69BA", "#3A94C5", "#DFA000", "#F85552", "#8DA101"]),
        "dark": dict(bg="#232A2E", card="#2D353B", fg="#D3C6AA", muted="#343F44", mfg="#859289", border="#475258",
                     pri="#83C092", pfg="#232A2E", inc="#A7C080", exp="#E67E80",
                     ch=["#83C092", "#E69875", "#D699B6", "#7FBBB3", "#DBBC7F", "#E67E80", "#A7C080"]),
    },
    # Visual Studio Code's default Light+ and Dark+ (microsoft/vscode, extensions/theme-defaults and the
    # workbench's color registry). Dark+'s secondary text is its foreground at 70%, blended here.
    "vscode": {
        "name": "VS Code", "variants": ("Light+", "Dark+"),
        "light": dict(bg="#F3F3F3", card="#FFFFFF", fg="#000000", muted="#E5EBF1", mfg="#717171", border="#D4D4D4",
                      pri="#007ACC", pfg="#FFFFFF", inc="#008000", exp="#A31515",
                      ch=["#007ACC", "#AF00DB", "#795E26", "#267F99", "#A31515", "#008000", "#0000FF", "#098658", "#811F3F", "#001080"]),
        "dark": dict(bg="#252526", card="#1E1E1E", fg="#D4D4D4", muted="#333333", mfg="#9A9A9A", border="#444444",
                     pri="#007ACC", pfg="#FFFFFF", inc="#6A9955", exp="#F14C4C",
                     ch=["#007ACC", "#CE9178", "#C586C0", "#4EC9B0", "#DCDCAA", "#569CD6", "#D16969", "#B5CEA8", "#9CDCFE", "#6A9955"]),
    },
    # Night Owl and Light Owl by Sarah Drasner (sdras/night-owl-vscode-theme).
    "night-owl": {
        "name": "Night Owl", "variants": ("Light Owl", "Night Owl"),
        "light": dict(bg="#F0F0F0", card="#FBFBFB", fg="#403F53", muted="#E0E0E0", mfg="#989FB1", border="#D9D9D9",
                      pri="#2AA298", pfg="#FFFFFF", inc="#08916A", exp="#DE3D3B",
                      ch=["#2AA298", "#994CC3", "#4876D6", "#C96765", "#AA0982", "#0C969B", "#BC5454", "#E0AF02", "#288ED7", "#D6438A"]),
        "dark": dict(bg="#010E1A", card="#011627", fg="#D6DEEB", muted="#1D3B53", mfg="#637777", border="#122D42",
                     pri="#82AAFF", pfg="#011627", inc="#22DA6E", exp="#EF5350",
                     ch=["#82AAFF", "#ECC48D", "#C792EA", "#7FDBCA", "#F78C6C", "#C5E478", "#FF5874", "#FFCB8B", "#21C7A8", "#7E57C2"]),
    },
}


def theme_colors(p: dict, dark: bool) -> dict[str, str]:
    foreground = readable(p["fg"], [p["bg"], p["card"], p["muted"]], TEXT, dark)
    secondary = readable(p["mfg"], [p["bg"], p["card"], p["muted"]], TEXT, dark)
    primary, on_primary = p["pri"], p["pfg"]
    lightness, chroma, hue = to_oklch(primary)
    # The accent moves away from the text drawn on it.
    step = -0.01 if luminance(on_primary) > luminance(primary) else 0.01
    while contrast(primary, on_primary) < TEXT and 0.02 < lightness < 0.98:
        lightness += step
        primary = oklch(lightness, chroma, hue)
    series = list(p["ch"])
    i = 0
    while len(series) < 12:  # a second round of the same hues, one step lighter (darker in dark)
        l2, c2, h2 = to_oklch(p["ch"][i % len(p["ch"])])
        series.append(oklch(min(0.9, max(0.3, l2 + (-0.13 if dark else 0.13))), c2 * 0.8, h2))
        i += 1
    if series[0] == p["pri"]:
        series[0] = primary
    series = [readable(color, [p["card"]], MARK, dark) for color in series]
    l3, c3, h3 = to_oklch(secondary)
    colors = {
        "background": p["bg"],
        "foreground": foreground,
        "card": p["card"],
        "primary": primary,
        "primary-foreground": on_primary,
        "muted": p["muted"],
        "muted-foreground": secondary,
        "border": p["border"],
        **{f"chart-{n + 1}": color for n, color in enumerate(series)},
        "chart-muted": oklch(0.55 if dark else 0.68, min(c3, 0.02), h3),
        "chart-income": readable(p["inc"], [p["card"]], MARK, dark),
        "chart-expense": readable(p["exp"], [p["card"]], MARK, dark),
    }
    return {token: value.upper() for token, value in colors.items()}


def manifest() -> dict:
    themes = []
    for key, family in PALETTES.items():
        themes.append(
            {
                "key": key,
                "name": {"en": family["name"], "pt-BR": family["name"]},
                "light": theme_colors(family["light"], dark=False),
                "dark": theme_colors(family["dark"], dark=True),
                "radius": RADIUS,
            }
        )
    return {
        "id": "augustaklug/securo-editor-themes",
        "name": {"en": "Editor themes", "pt-BR": "Temas de editor"},
        "description": {
            "en": "Thirteen looks borrowed from code editors, each in light and dark: GitHub, VS Code, One, Nord, Solarized, Rosé Pine, Everforest, Catppuccin, Gruvbox, Night Owl, Tokyo Night, Dracula and Monokai.",
            "pt-BR": "Treze aparências emprestadas de editores de código, cada uma em claro e escuro: GitHub, VS Code, One, Nord, Solarized, Rosé Pine, Everforest, Catppuccin, Gruvbox, Night Owl, Tokyo Night, Dracula e Monokai.",
        },
        "version": "0.2.0",
        "repository": "https://github.com/augustaklug/securo-editor-themes",
        "license": "AGPL-3.0-only",
        "min_securo_version": "0.24.0",
        "contributes": {"themes": themes},
    }


def adjustments() -> list[tuple[str, str, str, str, str]]:
    """Every color that differs from its theme's original: (theme, variant, role, original, used)."""
    roles = (("fg", "foreground", "texto"), ("mfg", "muted-foreground", "texto secundário"), ("pri", "primary", "acento"),
             ("inc", "chart-income", "entradas"), ("exp", "chart-expense", "saídas"))
    moved = []
    for family in PALETTES.values():
        for mode, variant in zip(("light", "dark"), family["variants"]):
            p, colors = family[mode], theme_colors(family[mode], dark=mode == "dark")
            for source, token, role in roles:
                if p[source].upper() != colors[token]:
                    moved.append((family["name"], variant, role, p[source].upper(), colors[token]))
            for n, original in enumerate(p["ch"]):
                if n and original.upper() != colors[f"chart-{n + 1}"]:
                    moved.append((family["name"], variant, f"série {n + 1}", original.upper(), colors[f"chart-{n + 1}"]))
    return moved


def rendered() -> str:
    return json.dumps(manifest(), indent=2, ensure_ascii=False) + "\n"


START, END = "<!-- ajustes:início -->", "<!-- ajustes:fim -->"


def adjustments_table() -> str:
    rows = ["| Tema | Variante | Papel | Original | Usada |", "|---|---|---|---|---|"]
    rows += [f"| {theme} | {variant} | {role} | `{original}` | `{used}` |" for theme, variant, role, original, used in adjustments()]
    return "\n".join(rows)


def details_with_table(details: str) -> str:
    """DETALHES.md with the table between its two markers replaced by the current one."""
    head, rest = details.split(START)
    return f"{head}{START}\n{adjustments_table()}\n{END}{rest.split(END)[1]}"


if __name__ == "__main__":
    (ROOT / "securo-plugin.json").write_text(rendered(), encoding="utf-8", newline="\n")
    details = ROOT / "DETALHES.md"
    details.write_text(details_with_table(details.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    print(f"securo-plugin.json: {len(PALETTES)} themes, {len(adjustments())} colors adjusted")
