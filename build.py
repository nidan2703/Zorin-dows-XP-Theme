#!/usr/bin/env python3
"""Generate the Luna Neo theme family (updated Windows XP and Vista looks for Zorin OS).

Each variant gets a GNOME Shell theme (taskbar, Start button and themed Start
menu, layered on top of Zorin's own shell theme so the Zorin Menu keeps its layout) and GTK3/GTK4 themes
(XP/Vista-style title bars, window buttons and selection colours on top of Zorin's
GTK themes).

    python3 build.py            -> writes ./themes/Luna-Neo-<Variant>/ and
                                   ./themes/Luna-Neo-<Variant>-Dark/
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "themes"

# Zorin themes we layer on top of. The shell base is the one currently in use,
# which keeps the Zorin Menu's layout exactly as it is now.
# Dark variants use Zorin's matching dark theme instead.
ZORIN_BASE = "/usr/share/themes/ZorinBlue-{mode}"

# Colours that differ between the light and the dark variants.
MODES = {
    "Light": dict(
        menu_bg="#ffffff", menu_fg="#000000", side_fg="#0a246a",
        side_line="rgba(10, 36, 106, 0.18)", popover_fg="#123354",
        adw_colors=""),
    "Dark": dict(
        menu_bg="#111111", menu_fg="#f0f0f0", side_fg="#e4ebfa",
        side_line="rgba(255, 255, 255, 0.15)", popover_fg="#e8e8e8",
        adw_colors="""
@define-color window_bg_color #161616;
@define-color window_fg_color #eeeeee;
@define-color window_backdrop_color #161616;
@define-color window_backdrop_fg_color #999999;
@define-color view_bg_color #0c0c0c;
@define-color view_fg_color #eeeeee;
@define-color view_backdrop_color #0c0c0c;
@define-color view_backdrop_fg_color #999999;
@define-color sidebar_bg_color #1c1c1c;
@define-color sidebar_backdrop_color #181818;
@define-color secondary_sidebar_bg_color #181818;
@define-color secondary_sidebar_backdrop_color #161616;
@define-color card_bg_color rgba(255, 255, 255, 0.06);
@define-color card_fg_color #eeeeee;
@define-color card_backdrop_color rgba(255, 255, 255, 0.04);
@define-color card_backdrop_fg_color #999999;
@define-color dialog_bg_color #1c1c1c;
@define-color popover_bg_color #1c1c1c;
@define-color popover_fg_color #eeeeee;
@define-color thumbnail_bg_color #1c1c1c;
@define-color thumbnail_fg_color #eeeeee;
"""),
}

GREEN_START = dict(start_top="#5cc15c", start_bot="#2a8a2a", start_edge="#1d6a1d")

VARIANTS = {
    # The three colour schemes Windows XP shipped with ...
    "Blue": dict(
        side_bg="#d3e5fa",
        label="Blue (Luna)",
        bar_top="#3f86f5", bar_bot="#1747b8", bar_edge="#0c3593", bar_fg="#ffffff",
        title_top="#3d8df7", title_bot="#0a50d6", title_fg="#ffffff",
        idle_top="#9db7f2", idle_bot="#7f9ee3", idle_fg="#e8efff",
        btn_top="#6aa6ff", btn_bot="#2a68e0",
        accent="#316ac5", overlay="255,255,255", **GREEN_START),
    "OliveGreen": dict(
        side_bg="#e6ecd4",
        label="Olive Green",
        bar_top="#b6c88f", bar_bot="#7c9150", bar_edge="#5f7238", bar_fg="#ffffff",
        title_top="#b5c78e", title_bot="#7a9150", title_fg="#ffffff",
        idle_top="#dbe2c6", idle_bot="#c9d3ad", idle_fg="#f7f9f0",
        btn_top="#c9d8a6", btn_bot="#8da35f",
        accent="#7f9450", overlay="255,255,255",
        start_top="#7fb04c", start_bot="#4b7a22", start_edge="#3b6119"),
    "Silver": dict(
        side_bg="#ececf2",
        label="Silver",
        bar_top="#fbfbfd", bar_bot="#b8bbcb", bar_edge="#8e91a5", bar_fg="#1c1c28",
        title_top="#fdfdfe", title_bot="#c3c5d4", title_fg="#1c1c28",
        idle_top="#f4f4f6", idle_bot="#e4e5ea", idle_fg="#8a8a98",
        btn_top="#ffffff", btn_bot="#cfd1dd", btn_fg="#3c3d4f",
        accent="#6f7a9b", overlay="0,0,0", **GREEN_START),
    # ... plus the later official variants (Media Center, Zune, Embedded).
    "Royale": dict(
        side_bg="#d6e1f5",
        label="Royale (Media Center)",
        bar_top="#3a6fdc", bar_bot="#0e2a7c", bar_edge="#081d5a", bar_fg="#ffffff",
        title_top="#3b74e4", title_bot="#0f379f", title_fg="#ffffff",
        idle_top="#8ea3d6", idle_bot="#6f86c0", idle_fg="#e3e9f8",
        btn_top="#5d8ff0", btn_bot="#1d47b6",
        accent="#3360ad", overlay="255,255,255", **GREEN_START),
    "RoyaleNoir": dict(
        side_bg="#e6e6e6",
        label="Royale Noir",
        bar_top="#555555", bar_bot="#0c0c0c", bar_edge="#000000", bar_fg="#ffffff",
        title_top="#585858", title_bot="#111111", title_fg="#ffffff",
        idle_top="#9a9a9a", idle_bot="#777777", idle_fg="#eeeeee",
        btn_top="#6e6e6e", btn_bot="#2a2a2a",
        accent="#4a74c9", overlay="255,255,255", **GREEN_START),
    "Zune": dict(
        side_bg="#f3e7dc",
        label="Zune",
        bar_top="#454545", bar_bot="#0a0a0a", bar_edge="#000000", bar_fg="#ffffff",
        title_top="#474747", title_bot="#0e0e0e", title_fg="#ffffff",
        idle_top="#999999", idle_bot="#767676", idle_fg="#eeeeee",
        btn_top="#5e5e5e", btn_bot="#222222",
        accent="#e8741c", overlay="255,255,255",
        start_top="#ffa64d", start_bot="#d9620a", start_edge="#a84a05"),
    "Embedded": dict(
        side_bg="#dce5f5",
        label="Embedded",
        bar_top="#5c86da", bar_bot="#2a4c9e", bar_edge="#1c3878", bar_fg="#ffffff",
        title_top="#5b88df", title_bot="#2850ae", title_fg="#ffffff",
        idle_top="#a7b8de", idle_bot="#8ea2cf", idle_fg="#eef2fb",
        btn_top="#7ea2ea", btn_bot="#3a62c0",
        accent="#3a6cc0", overlay="255,255,255", **GREEN_START),
    # ... and Windows Vista Aero.
    "Vista": dict(
        style="vista",
        side_bg="transparent",
        label="Vista (Aero)",
        bar_top="#364a54", bar_bot="#0d161b", bar_edge="#1a2c36", bar_fg="#ffffff",
        title_top="#78aec6", title_bot="#5b92ad", title_fg="#0b1c26",
        idle_top="#d2e4ec", idle_bot="#b5d0dc", idle_fg="#466170",
        btn_top="#dcecf4", btn_bot="#6d99ae", btn_fg="#122633",
        accent="#2c92d8", overlay="255,255,255",
        start_top="#3898c8", start_bot="#0d2a3a", start_edge="#08141c"),
}

# Zorin logo (from zorin-menu's zorin-icon-symbolic.svg), each bar painted in
# one of the four Windows-flag colours.
START_LOGO = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 16 16">
  <defs>
    <linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a4a"/><stop offset="1" stop-color="#e2361a"/></linearGradient>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6e23a"/><stop offset="1" stop-color="#5aa500"/></linearGradient>
    <linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4cc3ff"/><stop offset="1" stop-color="#0a78d6"/></linearGradient>
    <linearGradient id="y" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdb4d"/><stop offset="1" stop-color="#f5a000"/></linearGradient>
  </defs>
  <g stroke="#ffffff" stroke-opacity="0.75" stroke-width="0.45" stroke-linejoin="round" paint-order="stroke">
    <path fill="url(#r)" d="M3.385 3.994L4.536 2h6.928l1.151 1.994z"/>
    <path fill="url(#g)" d="M14.923 8l-1.161 2.012H6.394l7.368-4.025z"/>
    <path fill="url(#b)" d="M1.077 8l1.161-2.012h7.368l-7.368 4.025z"/>
    <path fill="url(#y)" d="M3.385 12.006L4.536 14h6.928l1.151-1.994z"/>
  </g>
</svg>
"""


def vista_orb_svg(state="normal"):
    """Windows Vista Aero circular glossy Start Orb with the 4-colour Zorin logo."""
    palettes = {
        "normal": dict(
            sphere_top="#294858", sphere_mid="#0c1c26", sphere_bot="#15475e",
            glow_color="#3ee4ff", glow_op="0.62", rim_top="#eef8ff", rim_bot="#4d6876",
            shine_top="0.66", shine_bot="0.10"),
        "hover": dict(
            sphere_top="#3cb4de", sphere_mid="#105375", sphere_bot="#1fb8dc",
            glow_color="#7af4ff", glow_op="0.92", rim_top="#ffffff", rim_bot="#68c6e4",
            shine_top="0.78", shine_bot="0.16"),
        "active": dict(
            sphere_top="#163f54", sphere_mid="#081f2e", sphere_bot="#1a6f8c",
            glow_color="#38dcff", glow_op="0.72", rim_top="#c8ecfa", rim_bot="#345666",
            shine_top="0.52", shine_bot="0.08"),
    }
    p = palettes[state]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p['rim_top']}" stop-opacity="0.95"/>
      <stop offset="0.5" stop-color="#8ca8b6" stop-opacity="0.75"/>
      <stop offset="1" stop-color="{p['rim_bot']}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="sphere" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{p['sphere_top']}"/>
      <stop offset="0.48" stop-color="{p['sphere_mid']}"/>
      <stop offset="1" stop-color="{p['sphere_bot']}"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="88%" r="58%">
      <stop offset="0" stop-color="{p['glow_color']}" stop-opacity="{p['glow_op']}"/>
      <stop offset="0.55" stop-color="#1ca8d4" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="{p['shine_top']}"/>
      <stop offset="0.7" stop-color="#ffffff" stop-opacity="0.20"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="{p['shine_bot']}"/>
    </linearGradient>
    <linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8352"/><stop offset="1" stop-color="#df2e14"/></linearGradient>
    <linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b4ef44"/><stop offset="1" stop-color="#58a800"/></linearGradient>
    <linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cd0ff"/><stop offset="1" stop-color="#087ae0"/></linearGradient>
    <linearGradient id="y" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe25c"/><stop offset="1" stop-color="#f59c00"/></linearGradient>
  </defs>
  <circle cx="32" cy="32" r="30.5" fill="#061017" fill-opacity="0.92"/>
  <circle cx="32" cy="32" r="29" fill="url(#rim)"/>
  <circle cx="32" cy="32" r="27.2" fill="url(#sphere)"/>
  <circle cx="32" cy="32" r="27.2" fill="url(#glow)"/>
  <g transform="translate(15.5, 15.5) scale(2.0625)" stroke="#ffffff" stroke-opacity="0.65" stroke-width="0.35" stroke-linejoin="round" paint-order="stroke">
    <path fill="url(#r)" d="M3.385 3.994L4.536 2h6.928l1.151 1.994z"/>
    <path fill="url(#g)" d="M14.923 8l-1.161 2.012H6.394l7.368-4.025z"/>
    <path fill="url(#b)" d="M1.077 8l1.161-2.012h7.368l-7.368 4.025z"/>
    <path fill="url(#y)" d="M3.385 12.006L4.536 14h6.928l1.151-1.994z"/>
  </g>
  <path d="M 7.5 29 C 8.5 14 19 5.5 32 5.5 C 45 5.5 55.5 14 56.5 29 C 48 33.5 40 35 32 35 C 24 35 16 33.5 7.5 29 Z" fill="url(#shine)"/>
  <circle cx="32" cy="32" r="26.7" fill="none" stroke="#ffffff" stroke-opacity="0.32" stroke-width="1"/>
</svg>
"""


# Vista Aero curved, shadowed glossy taskbar strip.
# Width is narrow (8x48) so GNOME Shell's `background-size: contain; background-repeat: repeat;`
# scales it to the exact taskbar height and tiles it smoothly across any panel width.
VISTA_TASKBAR_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="8" height="48" viewBox="0 0 8 48" preserveAspectRatio="none">
  <defs>
    <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6b8594" stop-opacity="0.94"/>
      <stop offset="3%" stop-color="#58717e" stop-opacity="0.93"/>
      <stop offset="10%" stop-color="#3b515e" stop-opacity="0.92"/>
      <stop offset="47%" stop-color="#273944" stop-opacity="0.92"/>
      <stop offset="48%" stop-color="#142027" stop-opacity="0.94"/>
      <stop offset="85%" stop-color="#1b2c36" stop-opacity="0.93"/>
      <stop offset="96%" stop-color="#14222b" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#0b141a" stop-opacity="0.96"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="8" height="48" fill="url(#bar)"/>
  <rect x="0" y="0" width="8" height="1" fill="#ffffff" fill-opacity="0.34"/>
  <rect x="0" y="47" width="8" height="1" fill="#000000" fill-opacity="0.45"/>
</svg>
"""


# Subtle Vista Aero vertical smoke + diagonal glass sheen for the Start menu outer frame.
VISTA_MENU_BG_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200" preserveAspectRatio="none">
  <defs>
    <linearGradient id="smoke" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3c525e" stop-opacity="0.58"/>
      <stop offset="0.32" stop-color="#1a262e" stop-opacity="0.40"/>
      <stop offset="1" stop-color="#080e12" stop-opacity="0.72"/>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="0.85" y2="1">
      <stop offset="0" stop-color="#d4f0fa" stop-opacity="0.18"/>
      <stop offset="0.34" stop-color="#ffffff" stop-opacity="0.06"/>
      <stop offset="0.35" stop-color="#ffffff" stop-opacity="0.0"/>
      <stop offset="0.65" stop-color="#7ec8e2" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.12"/>
    </linearGradient>
  </defs>
  <rect width="200" height="200" fill="url(#smoke)"/>
  <rect width="200" height="200" fill="url(#sheen)"/>
</svg>
"""

SHELL_CSS = """/* Luna Neo {label} - GNOME Shell theme.
 * Everything not overridden here comes from Zorin's theme. */
@import url("file://{zorin_shell}");

/* ---- Taskbar ------------------------------------------------------------ */
/* Zorin Taskbar copies #panel's colour onto its outer actor as an inline
 * background-color, which becomes the start of this gradient. */
#panel {{
  background-color: {bar_top};
  color: {bar_fg};
}}

.zorintaskbarPanel {{
  background-gradient-direction: vertical;
  background-gradient-end: {bar_bot};
}}

.zorintaskbarPanel.dock {{
  border: 1px solid {bar_edge};
  box-shadow: none; /* the shell clips outer shadows to a square box */
}}

.zorintaskbarPanel #panel {{
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.35);
}}

#panel .panel-button,
#panel .panel-button.clock-display,
#panel .panel-button .clock {{
  color: {bar_fg};
}}

#panel .panel-button:hover,
#panel .panel-button:focus,
#panel .panel-button.clock-display:hover .clock {{
  box-shadow: inset 0 0 0 100px rgba({overlay}, 0.16);
}}

#panel .panel-button:active,
#panel .panel-button:checked,
#panel .panel-button.clock-display:checked .clock {{
  box-shadow: inset 0 0 0 100px rgba(0, 0, 0, 0.18);
}}

/* Running / focused apps */
#zorintaskbarScrollview .overview-tile:hover .dtp-container,
#zorintaskbarScrollview .overview-tile:selected .dtp-container {{
  background-color: rgba({overlay}, 0.16);
}}

#zorintaskbarScrollview .overview-tile:focus .dtp-container,
#zorintaskbarScrollview .overview-tile.focused .overview-icon {{
  background-color: rgba(0, 0, 0, 0.18);
  box-shadow: inset 0 1px 2px 0 rgba(0, 0, 0, 0.3);
}}

#zorintaskbarScrollview .overview-tile:active .dtp-container,
#zorintaskbarScrollview .overview-tile:checked .dtp-container {{
  background-color: rgba(0, 0, 0, 0.26);
}}

/* ---- Start button (the Zorin Menu button sits alone in the left box) ---- */
#panel #panelLeft .panel-button,
.zorintaskbarMainPanel #panelLeft .panel-button {{
  border: 1px solid {start_edge};
  border-radius: 11px 20px 20px 11px;
  margin: 4px 6px 4px 4px;
  -natural-hpadding: 16px;
  -minimum-hpadding: 12px;
  background-color: {start_top};
  background-gradient-direction: vertical;
  background-gradient-start: {start_top};
  background-gradient-end: {start_bot};
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.45);
}}

#panel #panelLeft .panel-button:hover,
#panel #panelLeft .panel-button:focus {{
  background-gradient-start: {start_top_hi};
  background-gradient-end: {start_top};
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.6);
}}

#panel #panelLeft .panel-button:active,
#panel #panelLeft .panel-button:checked {{
  background-gradient-start: {start_bot};
  background-gradient-end: {start_top};
  box-shadow: inset 0 2px 3px 0 rgba(0, 0, 0, 0.35);
}}

/* Hide the monochrome symbolic logo and paint the coloured one instead. */
#panel #panelLeft .panel-button .popup-menu-icon {{
  color: transparent;
  background-image: url("assets/start-logo.svg");
  background-size: contain;
  background-repeat: no-repeat;
}}

/* ---- Start menu: Zorin layout, XP colours ------------------------------ */
/* Blue frame = XP header/footer bands, white app column, tinted places column. */
.zorin-menu .popup-menu-content {{
  padding: 12px 5px;
  border-radius: 12px;
  border: 1px solid {bar_edge};
  background-color: {title_top};
  background-gradient-direction: vertical;
  background-gradient-start: {title_top};
  background-gradient-end: {title_bot};
  box-shadow: none;
}}

.zorin-menu .all-layout-box {{
  padding: 0;
}}

.zorin-menu .apps-box {{
  background-color: {menu_bg};
  border-radius: 8px 0 0 8px;
  padding: 6px;
  color: {menu_fg};
}}

.zorin-menu .shortcuts-box {{
  background-color: {side_bg};
  border-radius: 0 8px 8px 0;
  padding: 6px;
  color: {side_fg};
}}

.zorin-menu .vertical-separator {{
  margin: 0;
  width: 2px;
  background-color: #f0a040;
  border-right-width: 0;
}}

.zorin-menu .vertical-separator .popup-separator-menu-item-separator {{
  background-color: transparent;
}}

.zorin-menu .shortcuts-box .popup-separator-menu-item-separator {{
  background-color: {side_line};
}}

.zorin-menu .popup-menu-item:hover,
.zorin-menu .popup-menu-item:focus,
.zorin-menu .popup-menu-item.selected,
.zorin-menu .session-buttons-section .system-menu-action:hover,
.zorin-menu .session-buttons-section .system-menu-action:focus {{
  background-color: {accent};
  color: #ffffff;
}}

.zorin-menu .popup-menu-item:active,
.zorin-menu .popup-menu-item:checked {{
  background-color: {accent_dark};
  color: #ffffff;
}}

.zorin-menu .search-entry:focus {{
  border-color: {accent};
}}

/* ---- XP-style tooltips --------------------------------------------------- */
.dash-label {{
  background-color: #ffffe1;
  color: #000000;
  border: 1px solid #6e6e6e;
  border-radius: 4px;
  padding: 4px 8px;
  box-shadow: 0 2px 4px 0 rgba(0, 0, 0, 0.25);
}}
"""

# Shared GTK3/GTK4 rules for title bars and window buttons.
TITLEBAR_CSS = """
/* ---- XP title bars -------------------------------------------------- */
headerbar,
.titlebar:not(headerbar),
window.csd > .titlebar:not(headerbar) {{
  background-color: {title_bot};
  background-image: linear-gradient(to bottom, {title_hi}, {title_top} 3px, {title_bot} 85%, shade({title_bot}, 0.92));
  box-shadow: inset 0 1px rgba(255, 255, 255, 0.35);
  border-color: {bar_edge};
  color: {title_fg};
}}

headerbar:backdrop,
.titlebar:not(headerbar):backdrop {{
  background-color: {idle_bot};
  background-image: linear-gradient(to bottom, {idle_top}, {idle_bot});
  color: {idle_fg};
}}

headerbar .title,
.titlebar .title {{
  font-weight: bold;
  color: {title_fg};
  text-shadow: {title_shadow};
}}

headerbar:backdrop .title,
.titlebar:backdrop .title,
headerbar .subtitle {{
  color: {idle_fg};
  text-shadow: none;
}}

/* Window controls: XP squares with a white rim, bevel and bold glyphs */
headerbar button.titlebutton,
headerbar.default-decoration button.titlebutton,
.titlebar button.titlebutton,
.default-decoration.titlebar:not(headerbar) button.titlebutton,
window.background.chromium headerbar.titlebar button.titlebutton,
windowcontrols > button,
headerbar.default-decoration windowcontrols > button {{
  min-width: 21px;
  min-height: 21px;
  padding: 0;
  margin: 0 1px;
  border-radius: 3px;
  border: 1px solid #ffffff;
  background-color: {btn_bot};
  background-image: linear-gradient(135deg, {btn_top}, {btn_bot} 70%, shade({btn_bot}, 0.85));
  color: {btn_fg};
  box-shadow: inset 1px 1px rgba(255, 255, 255, 0.45), inset -1px -1px rgba(0, 0, 0, 0.25);
  -gtk-icon-shadow: 1px 0 {btn_fg};
}}

windowcontrols > button > image,
windowcontrols > button:hover > image,
windowcontrols > button:active > image {{
  background: none;
  border-radius: 3px;
  box-shadow: none;
  color: inherit;
}}

headerbar button.titlebutton:hover,
headerbar.default-decoration button.titlebutton:hover,
.titlebar button.titlebutton:hover,
window.background.chromium headerbar.titlebar button.titlebutton:hover,
windowcontrols > button:hover {{
  background-image: linear-gradient(135deg, shade({btn_top}, 1.12), shade({btn_bot}, 1.12) 70%, {btn_bot});
  box-shadow: inset 1px 1px rgba(255, 255, 255, 0.45), inset -1px -1px rgba(0, 0, 0, 0.25);
}}

headerbar button.titlebutton:active,
headerbar.default-decoration button.titlebutton:active,
.titlebar button.titlebutton:active,
window.background.chromium headerbar.titlebar button.titlebutton:active,
windowcontrols > button:active {{
  background-image: linear-gradient(135deg, shade({btn_bot}, 0.85), {btn_bot});
  box-shadow: inset 1px 1px rgba(0, 0, 0, 0.3);
}}

headerbar button.titlebutton.close,
headerbar.default-decoration button.titlebutton.close,
.titlebar button.titlebutton.close,
window.background.chromium headerbar.titlebar button.titlebutton.close,
windowcontrols > button.close {{
  background-color: #c8401c;
  background-image: linear-gradient(135deg, #f0906c, #d4461f 70%, #b5340f);
  color: #ffffff;
  -gtk-icon-shadow: 1px 0 #ffffff;
}}

headerbar button.titlebutton.close:hover,
headerbar.default-decoration button.titlebutton.close:hover,
.titlebar button.titlebutton.close:hover,
window.background.chromium headerbar.titlebar button.titlebutton.close:hover,
windowcontrols > button.close:hover {{
  background-image: linear-gradient(135deg, #ffab88, #e5552a 70%, #c43d15);
}}

headerbar button.titlebutton.close:active,
headerbar.default-decoration button.titlebutton.close:active,
.titlebar button.titlebutton.close:active,
window.background.chromium headerbar.titlebar button.titlebutton.close:active,
windowcontrols > button.close:active {{
  background-image: linear-gradient(135deg, #a52c0c, #d4461f);
  box-shadow: inset 1px 1px rgba(0, 0, 0, 0.3);
}}

headerbar button.titlebutton:backdrop,
.titlebar button.titlebutton:backdrop,
windowcontrols > button:backdrop {{
  opacity: 0.75;
}}

/* Ordinary buttons sitting on the title bar */
headerbar > button:not(.titlebutton):not(.suggested-action):not(.destructive-action),
headerbar > box > button:not(.suggested-action):not(.destructive-action),
headerbar > box > box > button:not(.suggested-action):not(.destructive-action),
headerbar > stackswitcher > button,
headerbar > box > stackswitcher > button {{
  color: {title_fg};
  background-color: rgba({overlay}, 0.12);
  background-image: none;
  border-color: rgba({overlay}, 0.25);
  box-shadow: none;
  text-shadow: none;
  -gtk-icon-shadow: none;
}}

headerbar > button:not(.titlebutton):hover,
headerbar > box > button:hover,
headerbar > box > box > button:hover,
headerbar > stackswitcher > button:hover,
headerbar > box > stackswitcher > button:hover {{
  background-color: rgba({overlay}, 0.22);
}}

headerbar > button:not(.titlebutton):checked,
headerbar > box > button:checked,
headerbar > box > box > button:checked,
headerbar > stackswitcher > button:checked,
headerbar > box > stackswitcher > button:checked {{
  background-color: rgba(0, 0, 0, 0.2);
}}

headerbar popover {{
  color: {popover_fg};
  text-shadow: none;
}}

/* ---- Accent colour ---------------------------------------------------- */
selection,
*:selected,
row:selected,
.view:selected,
treeview.view:selected,
iconview:selected,
flowbox flowboxchild:selected,
calendar:selected {{
  background-color: {accent};
  color: #ffffff;
}}

button.suggested-action {{
  background-color: {accent};
  background-image: linear-gradient(to bottom, shade({accent}, 1.15), {accent});
  border-color: shade({accent}, 0.8);
  color: #ffffff;
}}

switch:checked {{
  background-color: {accent};
  background-image: none;
  border-color: shade({accent}, 0.85);
}}

progressbar progress,
scale highlight,
levelbar block.filled {{
  background-color: {accent};
  background-image: none;
  border-color: shade({accent}, 0.85);
}}

entry:focus,
entry:focus-within {{
  border-color: {accent};
  box-shadow: inset 0 0 0 1px {accent};
}}
"""

GTK3_CSS = """/* Luna Neo {label} - GTK 3 */
@import url("zorin-base.css");
""" + TITLEBAR_CSS

GTK4_CSS = """/* Luna Neo {label} - GTK 4 (plain GTK 4 apps and window frames of X11 apps) */
@import url("zorin-base.css");
@import url("libadwaita.css");
"""

# Loaded via ~/.config/gtk-4.0/gtk.css so libadwaita apps follow the theme too.
LIBADWAITA_CSS = """/* Luna Neo {label} - libadwaita colours */
@define-color accent_color shade({accent}, 0.9);
@define-color accent_bg_color {accent};
@define-color accent_fg_color #ffffff;
@define-color headerbar_bg_color {title_bot};
@define-color headerbar_fg_color {title_fg};
@define-color headerbar_backdrop_color {idle_bot};
@define-color headerbar_border_color {bar_edge};
@define-color sidebar_bg_color @window_bg_color;
{adw_colors}
toolbarview > .top-bar,
.top-bar {{
  background-image: linear-gradient(to bottom, {title_top}, {title_bot});
  color: {title_fg};
}}

toolbarview > .top-bar:backdrop,
.top-bar:backdrop {{
  background-image: linear-gradient(to bottom, {idle_top}, {idle_bot});
  color: {idle_fg};
}}

toolbarview > .top-bar headerbar,
.top-bar headerbar {{
  background: none;
  box-shadow: none;
}}
""" + TITLEBAR_CSS

# ---- Windows Vista Aero stylesheets -----------------------------------------

VISTA_SHELL_CSS = """/* Luna Neo {label} - GNOME Shell theme (Windows Vista Aero).
 * Everything not overridden here comes from Zorin's theme. */
@import url("file://{zorin_shell}");

/* ---- Vista Aero Glass Taskbar ------------------------------------------- */
/* Zorin Taskbar copies #panel's rgba() onto its outer actor; the narrow SVG
 * strip scales to any panel height via `contain` and tiles smoothly across
 * the full width with `repeat`, giving the same curved, shadowed Aero gloss
 * as the window title bars. */
#panel {{
  background-color: rgba(14, 22, 27, 0.88);
  color: #ffffff;
}}

.zorintaskbarPanel {{
  background-image: url("assets/vista-taskbar.svg");
  background-size: contain;
  background-repeat: repeat;
}}

.zorintaskbarPanel.dock {{
  border: 1px solid rgba(150, 192, 212, 0.32);
  box-shadow: none; /* the shell clips outer shadows to a square box */
}}

.zorintaskbarPanel #panel {{
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.34);
}}

#panel .panel-button,
#panel .panel-button.clock-display,
#panel .panel-button .clock {{
  color: #ffffff;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.65);
}}

#panel .panel-button:hover,
#panel .panel-button:focus,
#panel .panel-button.clock-display:hover .clock {{
  box-shadow: inset 0 0 0 100px rgba(120, 212, 245, 0.22);
}}

#panel .panel-button:active,
#panel .panel-button:checked,
#panel .panel-button.clock-display:checked .clock {{
  box-shadow: inset 0 0 0 100px rgba(0, 0, 0, 0.28);
}}

/* Running / focused apps: Vista frosted glass taskbar tiles */
#zorintaskbarScrollview .overview-tile:hover .dtp-container,
#zorintaskbarScrollview .overview-tile:selected .dtp-container {{
  background-color: rgba(125, 215, 248, 0.22);
  box-shadow: inset 0 0 0 1px rgba(190, 238, 255, 0.45);
}}

#zorintaskbarScrollview .overview-tile:focus .dtp-container,
#zorintaskbarScrollview .overview-tile.focused .overview-icon {{
  background-color: rgba(255, 255, 255, 0.14);
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.36);
}}

#zorintaskbarScrollview .overview-tile:active .dtp-container,
#zorintaskbarScrollview .overview-tile:checked .dtp-container {{
  background-color: rgba(0, 0, 0, 0.30);
  box-shadow: inset 0 0 0 1px rgba(130, 215, 245, 0.45);
}}

/* ---- Vista Pearl Start Orb ---------------------------------------------- */
#panel #panelLeft .panel-button,
.zorintaskbarMainPanel #panelLeft .panel-button {{
  border: none;
  border-radius: 999px !important;
  margin: 2px 6px 2px 4px;
  padding: 0;
  -natural-hpadding: 8px;
  -minimum-hpadding: 8px;
  background-color: transparent;
  background-image: url("assets/vista-orb.svg");
  background-size: contain;
  background-position: center;
  background-repeat: no-repeat;
  box-shadow: none;
}}

#panel #panelLeft .panel-button:hover,
#panel #panelLeft .panel-button:focus {{
  background-image: url("assets/vista-orb-hover.svg");
  box-shadow: none;
}}

#panel #panelLeft .panel-button:active,
#panel #panelLeft .panel-button:checked {{
  background-image: url("assets/vista-orb-active.svg");
  box-shadow: none;
}}

/* Hide the symbolic icon; the 4-colour logo is baked under the orb's glass dome. */
#panel #panelLeft .panel-button .popup-menu-icon {{
  color: transparent;
  background-image: none;
  icon-size: 24px;
}}

/* ---- Vista Aero Start Menu ---------------------------------------------- */
/* Dark smoky glass outer frame, framed left apps pane, dark glass right places
 * column with crisp white text and glassy bottom-right session buttons. */
.zorin-menu .popup-menu-content {{
  padding: 9px;
  border-radius: 10px;
  border: 1px solid rgba(205, 235, 248, 0.36);
  background-color: rgba(14, 21, 26, 0.88);
  background-image: url("assets/vista-menu-bg.svg");
  background-size: cover;
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.34);
}}

.zorin-menu .all-layout-box {{
  padding: 0;
}}

.zorin-menu .apps-box {{
  background-color: {menu_bg};
  border: 1px solid {vista_apps_border};
  border-radius: 6px;
  padding: 6px;
  color: {menu_fg};
}}

.zorin-menu .apps-box .popup-menu-item {{
  color: {menu_fg};
  border-radius: 4px;
}}

.zorin-menu .apps-box .popup-menu-item:hover,
.zorin-menu .apps-box .popup-menu-item:focus,
.zorin-menu .apps-box .popup-menu-item.selected {{
  background-color: {accent};
  background-gradient-direction: vertical;
  background-gradient-start: #5cb8f2;
  background-gradient-end: #247cc8;
  color: #ffffff;
  box-shadow: inset 0 0 0 1px rgba(175, 232, 255, 0.75);
}}

.zorin-menu .apps-box .popup-menu-item:active,
.zorin-menu .apps-box .popup-menu-item:checked {{
  background-color: {accent_dark};
  color: #ffffff;
}}

.zorin-menu .vertical-separator {{
  margin: 0;
  width: 6px;
  background-color: transparent;
  border-right-width: 0;
}}

.zorin-menu .vertical-separator .popup-separator-menu-item-separator {{
  background-color: transparent;
}}

.zorin-menu .shortcuts-box {{
  background-color: transparent;
  border-radius: 0 6px 6px 0;
  padding: 4px 4px 2px 6px;
  color: #ffffff;
}}

.zorin-menu .shortcuts-box .popup-menu-item,
.zorin-menu .shortcuts-box .user-menu-item,
.zorin-menu .shortcuts-box StLabel {{
  color: #ffffff;
  border-radius: 4px;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.65);
}}

.zorin-menu .shortcuts-box .popup-menu-item:hover,
.zorin-menu .shortcuts-box .popup-menu-item:focus,
.zorin-menu .shortcuts-box .popup-menu-item.selected {{
  background-color: rgba(255, 255, 255, 0.16);
  background-gradient-direction: vertical;
  background-gradient-start: rgba(255, 255, 255, 0.24);
  background-gradient-end: rgba(255, 255, 255, 0.08);
  color: #ffffff;
  box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.34);
}}

.zorin-menu .shortcuts-box .popup-menu-item:active,
.zorin-menu .shortcuts-box .popup-menu-item:checked {{
  background-color: rgba(0, 0, 0, 0.28);
  color: #ffffff;
  box-shadow: inset 0 0 0 1px rgba(180, 230, 250, 0.45);
}}

.zorin-menu .menu-user-avatar {{
  border-radius: 6px;
  border: 2px solid rgba(220, 240, 250, 0.65);
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.50);
}}

.zorin-menu .shortcuts-box .popup-separator-menu-item-separator {{
  background-color: rgba(255, 255, 255, 0.18);
  height: 1px;
}}

/* Vista glossy dark glass session buttons (Power / Lock / Logout) */
.zorin-menu .session-buttons-section {{
  padding: 4px 0 4px 0;
}}

.zorin-menu .session-buttons-section .system-menu-action {{
  border-radius: 5px;
  border: 1px solid rgba(255, 255, 255, 0.30);
  padding: 6px 12px !important;
  margin: 0 4px !important;
  color: #ffffff;
  background-color: rgba(40, 52, 60, 0.82);
  background-gradient-direction: vertical;
  background-gradient-start: rgba(102, 120, 130, 0.72);
  background-gradient-end: rgba(22, 30, 36, 0.88);
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.36);
}}

.zorin-menu .session-buttons-section .system-menu-action:hover,
.zorin-menu .session-buttons-section .system-menu-action:focus {{
  border-color: rgba(175, 232, 255, 0.82);
  background-gradient-start: rgba(96, 198, 246, 0.78);
  background-gradient-end: rgba(24, 110, 172, 0.90);
  color: #ffffff;
  box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.55);
}}

.zorin-menu .session-buttons-section .system-menu-action:active {{
  background-gradient-start: rgba(18, 72, 116, 0.90);
  background-gradient-end: rgba(46, 138, 194, 0.85);
  box-shadow: inset 0 1px 2px 0 rgba(0, 0, 0, 0.45);
}}

/* Start Search box */
.zorin-menu .search-entry {{
  background-color: {vista_search_bg};
  color: {menu_fg};
  border: 1px solid {vista_search_border};
  border-radius: 4px;
  box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.18);
}}

.zorin-menu .search-entry:focus {{
  background-color: {vista_search_bg};
  color: {menu_fg};
  border-color: {accent};
  box-shadow: inset 0 0 0 1px rgba(44, 146, 216, 0.45) !important;
}}

/* ---- Vista-style Aero glass tooltips ------------------------------------ */
.dash-label {{
  background-color: {vista_tip_top};
  background-gradient-direction: vertical;
  background-gradient-start: {vista_tip_top};
  background-gradient-end: {vista_tip_bot};
  color: {vista_tip_fg};
  border: 1px solid {vista_tip_border};
  border-radius: 4px;
  padding: 4px 8px;
  box-shadow: 0 2px 5px 0 rgba(0, 0, 0, 0.30);
}}
"""

VISTA_TITLEBAR_CSS = """
/* ---- Vista Aero glass title bars ---------------------------------------- */
headerbar,
.titlebar:not(headerbar),
window.csd > .titlebar:not(headerbar) {{
  background-color: {title_bot};
  background-image: {vista_title_grad};
  box-shadow: inset 0 1px rgba(255, 255, 255, {vista_title_shine});
  border-color: {vista_title_border};
  color: {title_fg};
}}

headerbar:backdrop,
.titlebar:not(headerbar):backdrop {{
  background-color: {idle_bot};
  background-image: {vista_idle_grad};
  color: {idle_fg};
}}

headerbar .title,
.titlebar .title {{
  font-weight: normal;
  color: {title_fg};
  text-shadow: {vista_title_shadow};
}}

headerbar:backdrop .title,
.titlebar:backdrop .title,
headerbar .subtitle {{
  color: {idle_fg};
  text-shadow: none;
}}

/* Vista Aero window controls: sleek glossy glass rectangles */
headerbar button.titlebutton,
headerbar.default-decoration button.titlebutton,
.titlebar button.titlebutton,
.default-decoration.titlebar:not(headerbar) button.titlebutton,
window.background.chromium headerbar.titlebar button.titlebutton,
windowcontrols > button,
headerbar.default-decoration windowcontrols > button {{
  min-width: 26px;
  min-height: 20px;
  padding: 0 2px;
  margin: 0 1px;
  border-radius: 3px;
  border: 1px solid {vista_btn_border};
  background-color: {btn_bot};
  background-image: {vista_btn_grad};
  color: {btn_fg};
  box-shadow: inset 0 1px rgba(255, 255, 255, {vista_btn_shine}), inset 0 -1px rgba(255, 255, 255, 0.16);
  -gtk-icon-shadow: {vista_btn_icon_shadow};
}}

windowcontrols > button > image,
windowcontrols > button:hover > image,
windowcontrols > button:active > image {{
  background: none;
  border-radius: 3px;
  box-shadow: none;
  color: inherit;
}}

headerbar button.titlebutton:hover,
headerbar.default-decoration button.titlebutton:hover,
.titlebar button.titlebutton:hover,
window.background.chromium headerbar.titlebar button.titlebutton:hover,
windowcontrols > button:hover {{
  border-color: rgba(20, 74, 114, 0.85);
  background-image: linear-gradient(to bottom, #d6f4ff 0%, #7ad0fa 48%, #2695dc 49%, #5ac2f5 100%);
  color: #ffffff;
  -gtk-icon-shadow: 0 1px 1px rgba(0, 0, 0, 0.45);
  box-shadow: inset 0 1px rgba(255, 255, 255, 0.85), 0 0 5px rgba(72, 204, 255, 0.72);
}}

headerbar button.titlebutton:active,
headerbar.default-decoration button.titlebutton:active,
.titlebar button.titlebutton:active,
window.background.chromium headerbar.titlebar button.titlebutton:active,
windowcontrols > button:active {{
  background-image: linear-gradient(to bottom, #6cb6db 0%, #2478b4 48%, #155384 49%, #2f96cf 100%);
  color: #ffffff;
  box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.40);
}}

headerbar button.titlebutton.close,
headerbar.default-decoration button.titlebutton.close,
.titlebar button.titlebutton.close,
window.background.chromium headerbar.titlebar button.titlebutton.close,
windowcontrols > button.close {{
  min-width: 34px;
  border-color: rgba(92, 22, 16, 0.78);
  background-color: #b83222;
  background-image: linear-gradient(to bottom, #efa296 0%, #d45d4d 48%, #ad2617 49%, #c83d2b 100%);
  color: #ffffff;
  -gtk-icon-shadow: 0 1px 1px rgba(0, 0, 0, 0.55);
  box-shadow: inset 0 1px rgba(255, 255, 255, 0.68), inset 0 -1px rgba(255, 190, 175, 0.25);
}}

headerbar button.titlebutton.close:hover,
headerbar.default-decoration button.titlebutton.close:hover,
.titlebar button.titlebutton.close:hover,
window.background.chromium headerbar.titlebar button.titlebutton.close:hover,
windowcontrols > button.close:hover {{
  border-color: rgba(120, 18, 10, 0.90);
  background-image: linear-gradient(to bottom, #ffbbb0 0%, #f05c48 48%, #c91f0d 49%, #eb4430 100%);
  box-shadow: inset 0 1px rgba(255, 255, 255, 0.85), 0 0 6px rgba(255, 85, 65, 0.78);
}}

headerbar button.titlebutton.close:active,
headerbar.default-decoration button.titlebutton.close:active,
.titlebar button.titlebutton.close:active,
window.background.chromium headerbar.titlebar button.titlebutton.close:active,
windowcontrols > button.close:active {{
  background-image: linear-gradient(to bottom, #b84232 0%, #8f1d10 48%, #701208 49%, #a32618 100%);
  box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.45);
}}

headerbar button.titlebutton:backdrop,
.titlebar button.titlebutton:backdrop,
windowcontrols > button:backdrop {{
  opacity: 0.65;
}}

/* Ordinary buttons sitting on the title bar */
headerbar > button:not(.titlebutton):not(.suggested-action):not(.destructive-action),
headerbar > box > button:not(.suggested-action):not(.destructive-action),
headerbar > box > box > button:not(.suggested-action):not(.destructive-action),
headerbar > stackswitcher > button,
headerbar > box > stackswitcher > button {{
  color: {title_fg};
  background-color: rgba({overlay}, 0.16);
  background-image: none;
  border-color: rgba({overlay}, 0.28);
  box-shadow: none;
  text-shadow: none;
  -gtk-icon-shadow: none;
}}

headerbar > button:not(.titlebutton):hover,
headerbar > box > button:hover,
headerbar > box > box > button:hover,
headerbar > stackswitcher > button:hover,
headerbar > box > stackswitcher > button:hover {{
  background-color: rgba({overlay}, 0.28);
}}

headerbar > button:not(.titlebutton):checked,
headerbar > box > button:checked,
headerbar > box > box > button:checked,
headerbar > stackswitcher > button:checked,
headerbar > box > stackswitcher > button:checked {{
  background-color: rgba(0, 0, 0, 0.20);
}}

headerbar popover {{
  color: {popover_fg};
  text-shadow: none;
}}

/* ---- Vista Aero accent colour ------------------------------------------- */
selection,
*:selected,
row:selected,
.view:selected,
treeview.view:selected,
iconview:selected,
flowbox flowboxchild:selected,
calendar:selected {{
  background-color: {accent};
  color: #ffffff;
}}

button.suggested-action {{
  background-color: {accent};
  background-image: linear-gradient(to bottom, #66c2f5 0%, {accent} 48%, #1e74ba 49%, #2c8cd4 100%);
  border-color: #1a649e;
  color: #ffffff;
}}

switch:checked {{
  background-color: {accent};
  background-image: none;
  border-color: shade({accent}, 0.85);
}}

progressbar progress,
scale highlight,
levelbar block.filled {{
  background-color: {accent};
  background-image: linear-gradient(to bottom, #6ad86a 0%, #30b830 48%, #1d9a1d 49%, #34c234 100%);
  border-color: #167a16;
}}

entry:focus,
entry:focus-within {{
  border-color: {accent};
  box-shadow: inset 0 0 0 1px {accent};
}}
"""

VISTA_GTK3_CSS = """/* Luna Neo {label} - GTK 3 (Windows Vista Aero) */
@import url("zorin-base.css");
""" + VISTA_TITLEBAR_CSS

VISTA_LIBADWAITA_CSS = """/* Luna Neo {label} - libadwaita colours (Windows Vista Aero) */
@define-color accent_color shade({accent}, 0.9);
@define-color accent_bg_color {accent};
@define-color accent_fg_color #ffffff;
@define-color headerbar_bg_color {title_bot};
@define-color headerbar_fg_color {title_fg};
@define-color headerbar_backdrop_color {idle_bot};
@define-color headerbar_border_color {vista_title_border};
@define-color sidebar_bg_color @window_bg_color;
{adw_colors}
toolbarview > .top-bar,
.top-bar {{
  background-image: {vista_title_grad};
  color: {title_fg};
}}

toolbarview > .top-bar:backdrop,
.top-bar:backdrop {{
  background-image: {vista_idle_grad};
  color: {idle_fg};
}}

toolbarview > .top-bar headerbar,
.top-bar headerbar {{
  background: none;
  box-shadow: none;
}}
""" + VISTA_TITLEBAR_CSS

VISTA_MODES = {
    "Light": dict(
        vista_apps_border="rgba(0, 0, 0, 0.45)",
        vista_search_bg="#ffffff",
        vista_search_border="#8a99a6",
        vista_tip_top="#ffffff",
        vista_tip_bot="#e4ecf6",
        vista_tip_fg="#1c2836",
        vista_tip_border="#768696",
        vista_title_grad="linear-gradient(to bottom, #c6e2ee 0%, #95c2d6 4px, #78aec6 47%, #5992ad 48%, #6ca3bc 85%, #5b92ad 100%)",
        vista_idle_grad="linear-gradient(to bottom, #dcebf2 0%, #c4dce6 48%, #b3cfd9 49%, #c2dae4 100%)",
        vista_title_shine="0.68",
        vista_title_border="#3c6678",
        vista_title_shadow="0 0 6px rgba(255, 255, 255, 0.90), 0 0 12px rgba(255, 255, 255, 0.72)",
        vista_btn_grad="linear-gradient(to bottom, rgba(255, 255, 255, 0.68) 0%, rgba(225, 242, 250, 0.42) 48%, rgba(85, 128, 150, 0.38) 49%, rgba(165, 208, 226, 0.48) 100%)",
        vista_btn_border="rgba(26, 48, 62, 0.58)",
        vista_btn_shine="0.75",
        vista_btn_icon_shadow="0 1px 0 rgba(255, 255, 255, 0.55)",
        overlay="0,0,0",
    ),
    "Dark": dict(
        title_top="#273944", title_bot="#14222b", title_fg="#ffffff",
        idle_top="#35424a", idle_bot="#232d33", idle_fg="#a8b8c2",
        btn_top="#567282", btn_bot="#18262e", btn_fg="#ffffff",
        vista_apps_border="rgba(255, 255, 255, 0.16)",
        vista_search_bg="#0b1014",
        vista_search_border="rgba(255, 255, 255, 0.24)",
        vista_tip_top="#28343c",
        vista_tip_bot="#141c22",
        vista_tip_fg="#f0f6fa",
        vista_tip_border="rgba(195, 228, 244, 0.36)",
        vista_title_grad="linear-gradient(to bottom, #58717e 0%, #3b515e 4px, #273944 47%, #142027 48%, #1b2c36 85%, #14222b 100%)",
        vista_idle_grad="linear-gradient(to bottom, #3b4952 0%, #2b373f 48%, #1f292f 49%, #27333b 100%)",
        vista_title_shine="0.34",
        vista_title_border="#0c151a",
        vista_title_shadow="0 1px 2px rgba(0, 0, 0, 0.70)",
        vista_btn_grad="linear-gradient(to bottom, rgba(255, 255, 255, 0.34) 0%, rgba(160, 190, 206, 0.18) 48%, rgba(12, 22, 28, 0.52) 49%, rgba(56, 82, 96, 0.38) 100%)",
        vista_btn_border="rgba(0, 0, 0, 0.65)",
        vista_btn_shine="0.48",
        vista_btn_icon_shadow="0 1px 1px rgba(0, 0, 0, 0.60)",
        overlay="255,255,255",
    ),
}

INDEX_THEME = """[Desktop Entry]
Type=X-GNOME-Metatheme
Name=Luna Neo {label}{suffix}
Comment={theme_comment}
Encoding=UTF-8

[X-GNOME-Metatheme]
GtkTheme=Luna-Neo-{key}{suffix}
MetacityTheme=Luna-Neo-{key}{suffix}
IconTheme={icon_theme}
"""


def lighten(hex_color, amount):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    mix = lambda c: round(c + (255 - c) * amount)
    return "#{:02x}{:02x}{:02x}".format(mix(r), mix(g), mix(b))


def darken(hex_color, amount):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return "#{:02x}{:02x}{:02x}".format(*(round(c * (1 - amount)) for c in (r, g, b)))


def build(key, v, mode):
    base = ZORIN_BASE.format(mode=mode)
    suffix = "-Dark" if mode == "Dark" else ""
    is_vista = v.get("style") == "vista"
    if mode == "Dark" and not is_vista:
        # Places column: the variant's title-bar colour, darkened almost to black.
        v = dict(v, side_bg=darken(v["title_bot"], 0.75))
    v = dict({"btn_fg": "#ffffff"}, **v)
    v = dict(v, **MODES[mode], key=key, suffix=suffix,
             icon_theme="Win11-black-dark" if mode == "Dark" else "Win11-black",
             zorin_shell=f"{base}/gnome-shell/gnome-shell.css",
             start_top_hi=lighten(v["start_top"], 0.2),
             accent_dark=darken(v["accent"], 0.15),
             title_hi=lighten(v["title_top"], 0.35),
             title_shadow="none" if v["title_fg"] != "#ffffff"
             else "0 1px 1px rgba(0, 0, 0, 0.45)",
             theme_comment="An updated Windows Vista Aero look for Zorin OS"
             if is_vista else "An updated Windows XP look for Zorin OS")
    if is_vista:
        v.update(VISTA_MODES[mode])
    root = OUT / f"Luna-Neo-{key}{suffix}"
    if is_vista:
        files = {
            "index.theme": INDEX_THEME,
            "gnome-shell/gnome-shell.css": VISTA_SHELL_CSS,
            "gtk-3.0/gtk.css": VISTA_GTK3_CSS,
            "gtk-3.0/gtk-dark.css": VISTA_GTK3_CSS,
            "gtk-4.0/gtk.css": GTK4_CSS,
            "gtk-4.0/gtk-dark.css": GTK4_CSS,
            "gtk-4.0/libadwaita.css": VISTA_LIBADWAITA_CSS,
            "gtk-4.0/.libadwaita": "",
        }
        raw_assets = {
            "gnome-shell/assets/vista-orb.svg": vista_orb_svg("normal"),
            "gnome-shell/assets/vista-orb-hover.svg": vista_orb_svg("hover"),
            "gnome-shell/assets/vista-orb-active.svg": vista_orb_svg("active"),
            "gnome-shell/assets/vista-taskbar.svg": VISTA_TASKBAR_SVG,
            "gnome-shell/assets/vista-menu-bg.svg": VISTA_MENU_BG_SVG,
        }
    else:
        files = {
            "index.theme": INDEX_THEME,
            "gnome-shell/gnome-shell.css": SHELL_CSS,
            "gtk-3.0/gtk.css": GTK3_CSS,
            "gtk-3.0/gtk-dark.css": GTK3_CSS,
            "gtk-4.0/gtk.css": GTK4_CSS,
            "gtk-4.0/gtk-dark.css": GTK4_CSS,
            "gtk-4.0/libadwaita.css": LIBADWAITA_CSS,
            "gtk-4.0/.libadwaita": "",
        }
        raw_assets = {
            "gnome-shell/assets/start-logo.svg": START_LOGO,
        }
    for rel, template in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(template.format(**v))
    for rel, content in raw_assets.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    # Flatpak apps can read ~/.themes but have their own /usr/share, so the GTK base
    # has to live inside the theme. An import from /usr/share/themes would fail there
    # and leave menus without a background.
    for gtk in ("gtk-3.0", "gtk-4.0"):
        shutil.copy(f"{base}/{gtk}/gtk.css", root / gtk / "zorin-base.css")
        shutil.copytree(f"{base}/{gtk}/assets", root / gtk / "assets", dirs_exist_ok=True)
    # Zorin Appearance only lists application themes that have a gtk-2.0 folder.
    shutil.copytree(f"{base}/gtk-2.0", root / "gtk-2.0", dirs_exist_ok=True)
    return root


if __name__ == "__main__":
    for key, variant in VARIANTS.items():
        for mode in MODES:
            print("built", build(key, variant, mode).relative_to(HERE))
