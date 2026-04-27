"""Shared HTML component builders for VeloRoute Streamlit app."""
from data import Destination, DISCIPLINES, score_color, score_label


# ── Weather icon SVGs ────────────────────────────────────────────
WEATHER_ICONS = {
    "sun": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4 12H2M22 12h-2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/></svg>',
    "cloud": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18a5 5 0 1 1 1.5-9.8A6 6 0 0 1 20 11.5 4 4 0 0 1 18 18Z"/></svg>',
    "partly": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="9" r="3"/><path d="M8 3v1M3 9H2M5 6 4 5M11 6l1-1M5 12l-1 1"/><path d="M11 19a4 4 0 1 1 1-7.7 5 5 0 0 1 9.5 1.7A3.5 3.5 0 0 1 19 19Z"/></svg>',
    "rain": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M7 15a5 5 0 1 1 1.5-9.8A6 6 0 0 1 20 8.5 4 4 0 0 1 18 15Z"/><path d="M9 19v2M13 18v3M17 19v2"/></svg>',
}

ICONS = {
    "navigation": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11 21 4l-7 17-2-8-9-2Z"/></svg>',
    "train": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 17l-2 4M15 17l2 4"/><circle cx="9" cy="14" r=".6" fill="{c}"/><circle cx="15" cy="14" r=".6" fill="{c}"/></svg>',
    "arrow-right": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "arrow-left": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>',
    "ruler": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17 17 3l4 4L7 21Z"/><path d="M7.5 12.5 9 14M11 9l1.5 1.5M14.5 5.5 16 7"/></svg>',
    "mountain": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20 10 8l4 6 2-3 5 9Z"/></svg>',
    "clock": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "flame": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s5 4 5 9a5 5 0 0 1-10 0c0-2 1-3 1-3s1 2 3 2c0-3 1-5 1-8Z"/></svg>',
    "download": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3M7 11l5 5 5-5M12 16V3"/></svg>',
    "heart": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10Z"/></svg>',
    "share": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7M16 6l-4-4-4 4M12 2v14"/></svg>',
    "info": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>',
    "search": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "filter": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18M6 12h12M10 19h4"/></svg>',
    "thermometer": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4a2 2 0 1 0-4 0v10a4 4 0 1 0 4 0Z"/><path d="M12 14V6"/></svg>',
    "droplet": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11Z"/></svg>',
    "wind": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h12a3 3 0 1 0-3-3M3 12h17a3 3 0 1 1-3 3M3 16h11a3 3 0 1 1-3 3"/></svg>',
    "chevron-right": '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg>',
    "logo": '<svg width="{s}" height="{s}" viewBox="0 0 32 32" fill="none"><circle cx="16" cy="16" r="15" stroke="{c}" stroke-width="1.75"/><path d="M10 21l3-7 3 4 4-9" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10" cy="21" r="1.6" fill="{c}"/><circle cx="20" cy="9" r="1.6" fill="{c}"/></svg>',
}


def icon(name: str, size: int = 20, color: str = "currentColor") -> str:
    tmpl = ICONS.get(name, "")
    return tmpl.replace("{s}", str(size)).replace("{c}", color)


def weather_icon_html(name: str, size: int = 20) -> str:
    svg = WEATHER_ICONS.get(name, WEATHER_ICONS["sun"])
    return svg.replace('width="20"', f'width="{size}"').replace('height="20"', f'height="{size}"')


# ── Discipline pill ──────────────────────────────────────────────
def discipline_pill(discipline: str, size: str = "sm") -> str:
    d = DISCIPLINES[discipline]
    c = d["color"]
    padding = "4px 10px" if size == "sm" else "6px 14px"
    font_size = 12 if size == "sm" else 13
    bg = _mix(c, "#fff", 0.14)
    border_c = _mix(c, "transparent", 0.24)
    return f"""<span style="display:inline-flex;align-items:center;gap:6px;padding:{padding};
border-radius:999px;background:{bg};color:{c};font-weight:600;font-size:{font_size}px;
letter-spacing:0.1px;border:1px solid {border_c};font-family:var(--font);">
  <span style="width:6px;height:6px;border-radius:999px;background:{c};display:inline-block;"></span>
  {d["label"]}
</span>"""


def _mix(color: str, with_color: str, ratio: float) -> str:
    """Simple color mixing fallback using color-mix CSS."""
    return f"color-mix(in srgb, {color} {int(ratio * 100)}%, {with_color})"


# ── Score badge ──────────────────────────────────────────────────
def score_badge_html(value: int, size: str = "md") -> str:
    c = score_color(value)
    dim = {"lg": 88, "md": 64, "sm": 48}[size]
    fs = {"lg": 30, "md": 22, "sm": 18}[size]
    return f"""<div style="width:{dim}px;height:{dim}px;border-radius:50%;background:#fff;
border:3px solid {c};display:grid;place-items:center;font-size:{fs}px;font-weight:700;
color:{c};box-shadow:0 4px 12px rgba(44,44,42,0.10);font-family:var(--font);">{value}</div>"""


# ── Score breakdown popover ──────────────────────────────────────
def score_breakdown_html(d: Destination) -> str:
    b = d.breakdown
    rows = [
        ("Wetter zur Ankunft",  b.weather,    35, "🌤"),
        ("Routen-Eignung",      b.route,      30, "🛤"),
        ("Reisezeit ÖV",        b.travel,     20, "🚆"),
        ("Beliebtheit",         b.popularity, 15, "❤️"),
    ]
    bars = ""
    for label, val, weight, emoji in rows:
        c = score_color(val)
        bars += f"""<div style="margin-bottom:14px;">
  <div style="display:flex;justify-content:space-between;font-size:13px;margin-bottom:6px;">
    <span style="display:flex;align-items:center;gap:8px;color:var(--stone-900);font-weight:500;">
      {emoji} {label} <span style="color:var(--stone-400);font-size:11px;">×{weight}%</span>
    </span>
    <span style="font-weight:600;color:{c};">{val}</span>
  </div>
  <div style="height:6px;background:var(--stone-200);border-radius:999px;overflow:hidden;">
    <div style="width:{val}%;height:100%;background:{c};border-radius:999px;"></div>
  </div>
</div>"""

    c = score_color(d.score)
    return f"""<div style="background:#fff;border-radius:14px;border:1px solid var(--stone-200);
padding:20px;box-shadow:var(--shadow-pop,0 12px 40px rgba(44,44,42,0.18));font-family:var(--font);">
  <div style="margin-bottom:16px;">
    <div style="font-size:11px;color:var(--stone-600);font-weight:600;letter-spacing:0.4px;text-transform:uppercase;margin-bottom:4px;">Score-Aufschlüsselung</div>
    <div style="font-size:18px;font-weight:700;color:var(--stone-900);">
      {d.name} <span style="font-size:14px;color:{c};margin-left:8px;">{d.score} · {score_label(d.score)}</span>
    </div>
  </div>
  {bars}
  <div style="padding:12px;background:var(--forest-pale);border-radius:10px;font-size:12.5px;color:var(--stone-600);font-style:italic;line-height:1.5;">
    {d.reason}
  </div>
</div>"""


# ── Weather chip ─────────────────────────────────────────────────
def weather_chip_html(d: Destination, compact: bool = False) -> str:
    padding = "4px 10px" if compact else "6px 12px"
    w_icon = weather_icon_html(d.weather.icon, size=15)
    return f"""<span style="display:inline-flex;align-items:center;gap:8px;padding:{padding};
background:var(--sky-light);color:var(--sky);border-radius:var(--r-pill);font-size:12.5px;
font-weight:600;font-family:var(--font);">
  {w_icon}
  <span style="color:var(--stone-900);font-weight:600;">{d.weather.temp}°</span>
  <span style="color:var(--stone-600);font-weight:500;">· {d.arrival}</span>
  <span style="color:var(--sky);font-weight:500;">· {d.weather.rain}%</span>
</span>"""


# ── SBB summary chip ─────────────────────────────────────────────
def sbb_summary_html(d: Destination) -> str:
    transfers_text = "Direkt" if d.sbb.transfers == 0 else f"{d.sbb.transfers} Umstieg{'e' if d.sbb.transfers > 1 else ''}"
    return f"""<span style="display:inline-flex;align-items:center;gap:8px;color:var(--stone-600);
font-size:13px;font-weight:500;font-family:var(--font);">
  <span style="display:inline-grid;place-items:center;width:22px;height:22px;background:#EB0000;
  color:#fff;font-weight:800;font-size:9.5px;border-radius:4px;letter-spacing:0.4px;">SBB</span>
  {d.sbb.duration} · {transfers_text}
</span>"""


# ── Stat row (icon + value + label) ─────────────────────────────
def stat_html(icon_name: str, value: str, label: str, accent: str = "var(--stone-600)") -> str:
    ic = icon(icon_name, size=14, color=accent)
    return f"""<div style="display:flex;flex-direction:column;gap:2px;">
  <span style="display:inline-flex;align-items:center;gap:5px;color:var(--stone-900);font-weight:600;font-size:12.5px;">
    {ic} {value}
  </span>
  <span style="font-size:11px;color:var(--stone-600);font-weight:500;letter-spacing:0.2px;text-transform:uppercase;">{label}</span>
</div>"""


# ── Destination card stacked ─────────────────────────────────────
def card_stacked_html(d: Destination) -> str:
    c = DISCIPLINES[d.discipline]["color"]
    sc = score_color(d.score)
    pill = discipline_pill(d.discipline)
    stats = "".join([
        stat_html("ruler",    f"{d.distance_km} km", "Distanz"),
        stat_html("mountain", f"{d.elevation_m} m",  "Höhe"),
        stat_html("flame",    d.difficulty,           "Level"),
    ])
    return f"""<div class="vr-card" style="cursor:pointer;overflow:visible;position:relative;">
  <div style="height:180px;background-image:url({d.image});background-size:cover;background-position:center;border-radius:14px 14px 0 0;position:relative;">
  </div>
  <div style="position:absolute;top:12px;left:12px;z-index:2;">{pill}</div>
  <div style="position:absolute;top:12px;right:12px;z-index:2;">
    <div style="width:64px;height:64px;border-radius:50%;background:#fff;border:3px solid {sc};
    display:grid;place-items:center;font-size:22px;font-weight:700;color:{sc};
    box-shadow:0 4px 12px rgba(44,44,42,0.10);">{d.score}</div>
  </div>
  <div style="padding:18px;font-family:var(--font);">
    <div style="display:flex;align-items:baseline;justify-content:space-between;">
      <h3 style="margin:0;font-size:19px;font-weight:700;color:var(--stone-900);letter-spacing:-0.2px;">{d.name}</h3>
      <span style="font-size:12px;color:var(--stone-600);font-weight:500;">Kanton {d.canton}</span>
    </div>
    <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
      {weather_chip_html(d)} {sbb_summary_html(d)}
    </div>
    <div style="margin-top:14px;padding-top:14px;border-top:1px solid var(--stone-200);
    display:grid;grid-template-columns:repeat(3,1fr);gap:8px;">
      {stats}
    </div>
    <p style="margin:14px 0 0;font-size:13px;font-style:italic;color:var(--stone-600);line-height:1.55;">{d.reason}</p>
  </div>
</div>"""


# ── Destination card horizontal ──────────────────────────────────
def card_horizontal_html(d: Destination) -> str:
    sc = score_color(d.score)
    pill = discipline_pill(d.discipline)
    stats = "".join([
        stat_html("ruler",    f"{d.distance_km} km", "Distanz"),
        stat_html("mountain", f"{d.elevation_m} m",  "Höhe"),
        stat_html("flame",    d.difficulty,           "Level"),
        stat_html("clock",    d.duration,             "Dauer"),
    ])
    return f"""<div class="vr-card" style="display:grid;grid-template-columns:200px 1fr;overflow:visible;cursor:pointer;position:relative;">
  <div style="background-image:url({d.image});background-size:cover;background-position:center;
  border-radius:14px 0 0 14px;min-height:200px;position:relative;">
    <div style="position:absolute;top:12px;left:12px;z-index:2;">{pill}</div>
  </div>
  <div style="padding:18px;position:relative;font-family:var(--font);">
    <div style="position:absolute;top:14px;right:14px;z-index:2;">
      <div style="width:64px;height:64px;border-radius:50%;background:#fff;border:3px solid {sc};
      display:grid;place-items:center;font-size:22px;font-weight:700;color:{sc};
      box-shadow:0 4px 12px rgba(44,44,42,0.10);">{d.score}</div>
    </div>
    <div style="padding-right:80px;">
      <h3 style="margin:0;font-size:19px;font-weight:700;color:var(--stone-900);letter-spacing:-0.2px;">{d.name}</h3>
      <div style="font-size:12.5px;color:var(--stone-600);font-weight:500;margin-top:2px;">Kanton {d.canton}</div>
    </div>
    <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
      {weather_chip_html(d)} {sbb_summary_html(d)}
    </div>
    <div style="margin-top:12px;display:flex;gap:18px;padding-top:12px;border-top:1px solid var(--stone-200);">
      {stats}
    </div>
    <p style="margin:10px 0 0;font-size:12.5px;font-style:italic;color:var(--stone-600);line-height:1.5;">{d.reason}</p>
  </div>
</div>"""


# ── Trending strip card (small) ──────────────────────────────────
def trend_card_html(d: Destination) -> str:
    sc = score_color(d.score)
    pill = discipline_pill(d.discipline)
    return f"""<div style="border:1px solid var(--stone-200);border-radius:14px;overflow:hidden;
background:#fff;box-shadow:var(--shadow-card);font-family:var(--font);">
  <div style="height:140px;background-image:url({d.image});background-size:cover;background-position:center;position:relative;">
    <div style="position:absolute;top:10px;left:10px;">{pill}</div>
    <div style="position:absolute;bottom:10px;right:10px;width:38px;height:38px;border-radius:999px;
    background:#fff;border:2px solid {sc};color:{sc};font-weight:700;font-size:14px;
    display:grid;place-items:center;">{d.score}</div>
  </div>
  <div style="padding:14px;">
    <div style="font-size:15px;font-weight:700;color:var(--stone-900);">{d.name}</div>
    <div style="font-size:12px;color:var(--stone-600);font-weight:500;margin-top:2px;">
      {d.canton} · {d.distance_km} km · {d.duration}
    </div>
  </div>
</div>"""


# ── Switzerland SVG map for results ─────────────────────────────
DEST_POSITIONS = {
    "lavaux":      (18, 70, ["lausanne"]),
    "emmental":    (46, 48, []),
    "lenzerheide": (80, 56, ["zurich", "chur"]),
    "aare":        (40, 44, []),
    "engadin":     (86, 64, ["zurich", "chur"]),
    "jura":        (26, 32, ["biel"]),
}
HUBS = {
    "zurich":   (60, 36, "Zürich HB"),
    "lausanne": (22, 64, "Lausanne"),
    "chur":     (78, 50, "Chur"),
    "biel":     (36, 42, "Biel/Bienne"),
}
ORIGIN = (38, 52, "Bern HB")


def _build_sbb_path(dest_id: str) -> str:
    x0, y0 = ORIGIN[0], ORIGIN[1]
    pos = DEST_POSITIONS.get(dest_id)
    if not pos:
        return ""
    px, py, via = pos
    stops = [(x0, y0)] + [HUBS[h][:2] for h in via] + [(px, py)]
    path = f"M {stops[0][0]} {stops[0][1]}"
    for i in range(1, len(stops)):
        ax, ay = stops[i - 1]
        bx, by = stops[i]
        cx = (ax + bx) / 2
        cy = (ay + by) / 2 - 2
        path += f" Q {cx} {cy}, {bx} {by}"
    return path


def switzerland_map_svg(destinations: list[Destination]) -> str:
    lines = ""
    for d in destinations:
        p = _build_sbb_path(d.id)
        if not p:
            continue
        c = DISCIPLINES[d.discipline]["color"]
        lines += f'<path d="{p}" stroke="#EB0000" stroke-width="0.7" stroke-dasharray="1.6 1.2" fill="none" stroke-linecap="round" opacity="0.6"/>\n'

    pins = ""
    for d in destinations:
        pos = DEST_POSITIONS.get(d.id)
        if not pos:
            continue
        px, py, _ = pos
        c = DISCIPLINES[d.discipline]["color"]
        sc = score_color(d.score)
        pins += f'''<g>
  <circle cx="{px}" cy="{py}" r="1.8" fill="{c}" stroke="#fff" stroke-width="0.6"/>
  <rect x="{px + 2.5}" y="{py - 4}" width="18" height="5" rx="1" fill="#fff" stroke="{c}" stroke-width="0.3"/>
  <text x="{px + 3.5}" y="{py - 0.6}" font-size="2.2" fill="{sc}" font-family="Inter" font-weight="700">{d.score}</text>
  <text x="{px + 8}" y="{py - 0.6}" font-size="2" fill="#5F5E5A" font-family="Inter">{d.name[:6]}</text>
</g>'''

    hub_dots = ""
    used_hubs: set[str] = set()
    for d in destinations:
        pos = DEST_POSITIONS.get(d.id)
        if pos:
            for h in pos[2]:
                used_hubs.add(h)
    for hid in used_hubs:
        hx, hy, hlabel = HUBS[hid]
        hub_dots += f'''<circle cx="{hx}" cy="{hy}" r="0.9" fill="#fff" stroke="#EB0000" stroke-width="0.4"/>
<text x="{hx + 1.4}" y="{hy + 0.6}" font-size="2.1" fill="#5F5E5A" font-family="Inter" font-weight="500">{hlabel}</text>'''

    ox, oy, olabel = ORIGIN
    return f"""<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%;position:absolute;inset:0;">
  <defs>
    <pattern id="grid" width="5" height="5" patternUnits="userSpaceOnUse">
      <path d="M 5 0 L 0 0 0 5" fill="none" stroke="rgba(58,125,68,0.10)" stroke-width="0.1"/>
    </pattern>
  </defs>
  <rect width="100" height="100" fill="url(#grid)"/>
  <path d="M8,38 L14,30 L22,26 L32,24 L42,22 L50,20 L58,22 L66,22 L74,26 L82,30 L88,36 L92,42 L94,50 L92,58 L88,64 L84,68 L78,72 L70,76 L62,80 L54,82 L46,82 L38,80 L30,76 L22,72 L16,66 L12,58 L10,50 L8,44 Z"
    fill="#F0F4EC" stroke="rgba(58,125,68,0.20)" stroke-width="0.3"/>
  <path d="M40,68 Q56,72 72,70 Q84,68 90,62 Q88,72 78,76 Q60,80 44,76 Q34,72 40,68 Z" fill="rgba(180,178,169,0.30)"/>
  <ellipse cx="18" cy="70" rx="8" ry="2.4" fill="rgba(74,158,188,0.55)" transform="rotate(-15 18 70)"/>
  <ellipse cx="28" cy="44" rx="5" ry="1.6" fill="rgba(74,158,188,0.55)" transform="rotate(-25 28 44)"/>
  <ellipse cx="33" cy="40" rx="3" ry="1" fill="rgba(74,158,188,0.55)" transform="rotate(-35 33 40)"/>
  <ellipse cx="54" cy="48" rx="4" ry="1.5" fill="rgba(74,158,188,0.55)" transform="rotate(20 54 48)"/>
  <ellipse cx="62" cy="40" rx="4" ry="1.2" fill="rgba(74,158,188,0.55)" transform="rotate(-30 62 40)"/>
  <ellipse cx="74" cy="28" rx="6" ry="1.6" fill="rgba(74,158,188,0.55)" transform="rotate(15 74 28)"/>
  {lines}
  {hub_dots}
  <circle cx="{ox}" cy="{oy}" r="2.6" fill="#3A7D44" stroke="#fff" stroke-width="0.8"/>
  <circle cx="{ox}" cy="{oy}" r="1" fill="#fff"/>
  <rect x="{ox + 3}" y="{oy - 2.4}" width="14" height="4" rx="1" fill="#fff" stroke="#EAE8E2" stroke-width="0.2"/>
  <text x="{ox + 4.5}" y="{oy + 0.6}" font-size="2.4" fill="#2C2C2A" font-family="Inter" font-weight="700">{olabel}</text>
  {pins}
</svg>"""
