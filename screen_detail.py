"""Destination detail screen."""
import streamlit as st
import plotly.graph_objects as go
from data import Destination, DISCIPLINES, score_color, score_label
from components import (
    discipline_pill, score_badge_html, score_breakdown_html,
    weather_chip_html, sbb_summary_html, stat_html, icon,
)


def _hourly_forecast(d: Destination) -> None:
    hours   = ["10:00","11:00","12:00","13:00","14:00","15:00","16:00","17:00"]
    icons   = [d.weather.icon, d.weather.icon, "sun", "sun", "partly", "partly", "cloud", "cloud"]
    temps   = [d.weather.temp + i if i <= 3 else d.weather.temp + 3 - (i - 3)
               for i in range(8)]
    rain    = [d.weather.rain, d.weather.rain, max(0, d.weather.rain - 5),
               0, 5, 10, 10, 15]
    icon_map = {"sun": "☀️", "partly": "⛅", "cloud": "☁️", "rain": "🌧"}

    items_html = ""
    for i, h in enumerate(hours):
        bg = "rgba(255,255,255,0.7)" if i == 0 else "transparent"
        emoji = icon_map.get(icons[i], "☀️")
        items_html += f"""<div style="flex:1;min-width:72px;text-align:center;padding:8px 4px;
border-radius:10px;background:{bg};">
  <div style="font-size:11.5px;color:var(--stone-600);font-weight:600;letter-spacing:0.2px;">{h}</div>
  <div style="font-size:22px;margin:6px 0 4px;">{emoji}</div>
  <div style="font-size:15px;font-weight:700;color:var(--stone-900);">{temps[i]}°</div>
  <div style="font-size:11px;color:var(--sky);font-weight:600;margin-top:2px;">{rain[i]}%</div>
</div>"""

    st.markdown(f"""<div style="background:var(--sky-light);border-radius:14px;padding:18px 20px;
display:flex;align-items:stretch;gap:4px;overflow-x:auto;font-family:var(--font);">
{items_html}
</div>""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    for col, ic, val, lbl in [
        (c1, "thermometer", f"{d.weather.temp}°",  "Schnitt"),
        (c2, "droplet",     f"{d.weather.rain}%",  "Regen"),
        (c3, "wind",        "12 km/h",             "Wind"),
    ]:
        with col:
            st.markdown(f"""<div style="background:#fff;border-radius:10px;padding:10px 12px;
border:1px solid var(--stone-200);display:flex;flex-direction:column;gap:2px;font-family:var(--font);">
  <span style="display:inline-flex;align-items:center;gap:6px;color:var(--stone-900);font-weight:700;font-size:14px;">
    {icon(ic, 14, "var(--sky)")} {val}
  </span>
  <span style="font-size:10.5px;color:var(--stone-600);font-weight:500;letter-spacing:0.3px;text-transform:uppercase;">{lbl}</span>
</div>""", unsafe_allow_html=True)


def _sbb_timeline(d: Destination) -> None:
    transfers = d.sbb.transfers
    tr_text = "Direkt" if transfers == 0 else f"{transfers} Umstieg{'e' if transfers > 1 else ''}"
    st.markdown(f"""<div style="background:#fff;border-radius:14px;padding:22px;
border:1px solid var(--stone-200);font-family:var(--font);">
  <div style="display:flex;align-items:center;gap:10px;margin-bottom:16px;">
    <span style="display:inline-grid;place-items:center;width:32px;height:22px;background:#EB0000;
    color:#fff;font-weight:800;font-size:11px;border-radius:4px;letter-spacing:0.4px;">SBB</span>
    <div style="font-size:15px;font-weight:700;color:var(--stone-900);">ÖV-Verbindung</div>
    <div style="margin-left:auto;font-size:12.5px;color:var(--stone-600);font-weight:500;">
      {d.sbb.duration} · {tr_text}
    </div>
  </div>
  <div style="display:grid;grid-template-columns:auto 1fr auto;gap:16px;align-items:center;">
    <div style="text-align:right;">
      <div style="font-size:22px;font-weight:700;color:var(--stone-900);">{d.sbb.departure}</div>
      <div style="font-size:12px;color:var(--stone-600);font-weight:500;">Bern HB</div>
    </div>
    <div style="position:relative;height:32px;">
      <div style="position:absolute;top:14px;left:6px;right:6px;height:4px;background:var(--sky-light);border-radius:999px;"></div>
      <div style="position:absolute;top:14px;left:6px;width:60%;height:4px;background:var(--sky);border-radius:999px;"></div>
      <div style="position:absolute;top:8px;left:0;width:16px;height:16px;border-radius:999px;background:var(--sky);border:3px solid #fff;box-shadow:0 0 0 1.5px var(--sky);"></div>
      {'<div style="position:absolute;top:10px;left:60%;transform:translateX(-50%);width:12px;height:12px;border-radius:999px;background:#fff;border:2.5px solid var(--sky);"></div>' if transfers > 0 else ''}
      <div style="position:absolute;top:8px;right:0;width:16px;height:16px;border-radius:999px;background:var(--forest);border:3px solid #fff;box-shadow:0 0 0 1.5px var(--forest);"></div>
    </div>
    <div>
      <div style="font-size:22px;font-weight:700;color:var(--stone-900);">{d.sbb.arrival}</div>
      <div style="font-size:12px;color:var(--stone-600);font-weight:500;">Ankunft</div>
    </div>
  </div>
</div>""", unsafe_allow_html=True)


def _elevation_chart(d: Destination) -> None:
    elevation = d.elevation_m
    raw = [0, 80, 200, 320, 480, 540, elevation, elevation - 120,
           elevation - 200, elevation - 350, elevation - 450, 200]
    x = [i / (len(raw) - 1) * d.distance_km for i in range(len(raw))]
    y = raw

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x, y=y, fill="tozeroy",
        fillcolor="rgba(200,230,203,0.6)",
        line=dict(color="#3A7D44", width=2),
        mode="lines", showlegend=False,
    ))
    fig.update_layout(
        height=120, margin=dict(l=0, r=0, t=4, b=0),
        paper_bgcolor="white", plot_bgcolor="white",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=True, gridcolor="#EAE8E2", zeroline=False,
                   tickfont=dict(size=10, color="#5F5E5A")),
    )
    st.markdown(f"""<div style="background:#fff;border:1px solid var(--stone-200);border-radius:12px;padding:16px;font-family:var(--font);">
<div style="display:flex;justify-content:space-between;margin-bottom:4px;">
  <span style="font-size:13px;font-weight:700;color:var(--stone-900);">Höhenprofil</span>
  <span style="font-size:12px;color:var(--stone-600);font-weight:500;">↑ {elevation} m · ↓ {elevation - 80} m</span>
</div>""", unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
    st.markdown("</div>", unsafe_allow_html=True)


def _route_map(d: Destination) -> None:
    st.markdown(f"""<div style="background:linear-gradient(180deg,#E9F0E2 0%,#DDE9D4 100%);
border-radius:14px;height:280px;position:relative;overflow:hidden;border:1px solid var(--stone-200);">
  <svg viewBox="0 0 400 280" style="position:absolute;inset:0;width:100%;height:100%;">
    <defs>
      <pattern id="g2" width="20" height="20" patternUnits="userSpaceOnUse">
        <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(58,125,68,0.18)" stroke-width="0.5"/>
      </pattern>
    </defs>
    <rect width="400" height="280" fill="url(#g2)"/>
    <path d="M0,210 Q120,175 200,192 T400,158" stroke="rgba(58,125,68,0.30)" stroke-width="1" fill="none"/>
    <path d="M0,140 Q140,115 220,132 T400,96" stroke="rgba(58,125,68,0.25)" stroke-width="1" fill="none"/>
    <ellipse cx="80" cy="210" rx="50" ry="14" fill="rgba(74,158,188,0.45)"/>
    <path d="M70,210 Q120,175 160,192 Q220,210 260,158 Q300,122 340,105"
      stroke="var(--forest,#3A7D44)" stroke-width="3.5" stroke-linecap="round" fill="none"/>
    <circle cx="70" cy="210" r="8" fill="#fff" stroke="#3A7D44" stroke-width="3"/>
    <circle cx="340" cy="105" r="8" fill="#3A7D44" stroke="#fff" stroke-width="3"/>
    <circle cx="160" cy="192" r="4" fill="#C8E6CB" stroke="#3A7D44" stroke-width="1.5"/>
    <circle cx="260" cy="158" r="4" fill="#C8E6CB" stroke="#3A7D44" stroke-width="1.5"/>
  </svg>
  <div style="position:absolute;top:14px;left:14px;padding:6px 12px;background:rgba(255,255,255,0.95);
  border-radius:8px;font-size:12px;color:var(--stone-900,#2C2C2A);font-weight:600;
  display:inline-flex;align-items:center;gap:6px;font-family:var(--font);">
    <span style="width:6px;height:6px;border-radius:999px;background:#3A7D44;display:inline-block;"></span>
    Veloroute · {d.distance_km} km
  </div>
</div>""", unsafe_allow_html=True)


def render_detail(dest: Destination, on_back) -> None:
    d = dest
    c = DISCIPLINES[d.discipline]["color"]
    sc = score_color(d.score)

    # Back button
    if st.button("← Zurück zu Destinationen", key="detail_back"):
        on_back()
        return

    # Hero
    st.markdown(f"""<div style="position:relative;height:460px;
background-image:linear-gradient(180deg,rgba(44,44,42,0.10) 0%,rgba(44,44,42,0.55) 100%),url({d.image});
background-size:cover;background-position:center;border-radius:0;margin:-1rem -1rem 0;">
  <div style="position:absolute;left:32px;right:32px;bottom:32px;color:#fff;font-family:var(--font);">
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;">
      {discipline_pill(d.discipline, "md")}
      <span style="font-size:12.5px;color:rgba(255,255,255,0.85);font-weight:500;">Kanton {d.canton}</span>
    </div>
    <h1 style="margin:0;font-size:56px;font-weight:700;letter-spacing:-1px;color:#fff;">{d.name}</h1>
    <p style="margin:10px 0 0;font-size:16px;color:rgba(255,255,255,0.92);font-style:italic;max-width:620px;line-height:1.5;">„{d.reason}"</p>
  </div>
</div>""", unsafe_allow_html=True)

    st.markdown('<div style="height:24px;"></div>', unsafe_allow_html=True)

    col_left, col_right = st.columns([1.6, 1], gap="large")

    # ── Left column ─────────────────────────────────────────────
    with col_left:
        # Score + actions card
        st.markdown(f"""<div style="background:#fff;border-radius:16px;padding:22px;
border:1px solid var(--stone-200);box-shadow:var(--shadow-card);
display:flex;align-items:center;gap:22px;font-family:var(--font);">
  <div>
    <div style="width:88px;height:88px;border-radius:50%;background:#fff;border:3px solid {sc};
    display:grid;place-items:center;font-size:30px;font-weight:700;color:{sc};
    box-shadow:0 4px 12px rgba(44,44,42,0.10);">{d.score}</div>
  </div>
  <div style="flex:1;">
    <div style="font-size:12px;color:var(--stone-600);font-weight:600;letter-spacing:0.4px;text-transform:uppercase;">VeloRoute Score</div>
    <div style="font-size:22px;font-weight:700;color:var(--stone-900);margin-top:2px;">{score_label(d.score)} für heute</div>
    <div style="font-size:13px;color:var(--stone-600);margin-top:2px;">Gewichtung: Wetter · Routen-Eignung · Reisezeit · Beliebtheit</div>
  </div>
  <div style="display:flex;gap:8px;">
    <button style="width:40px;height:40px;border-radius:10px;border:1px solid var(--stone-200);background:#fff;cursor:pointer;color:var(--stone-600);display:grid;place-items:center;" title="Speichern">❤️</button>
    <button style="width:40px;height:40px;border-radius:10px;border:1px solid var(--stone-200);background:#fff;cursor:pointer;color:var(--stone-600);display:grid;place-items:center;" title="Teilen">↗️</button>
  </div>
</div>""", unsafe_allow_html=True)

        with st.expander("Score-Aufschlüsselung anzeigen", expanded=False):
            st.markdown(score_breakdown_html(d), unsafe_allow_html=True)

        # Stat tiles
        stat_cols = st.columns(4)
        stat_data = [
            ("ruler",    f"{d.distance_km} km", "Distanz",       None),
            ("mountain", f"{d.elevation_m} m",  "Höhenmeter",    "var(--sunset)"),
            ("clock",    d.duration,             "Fahrtdauer",    None),
            ("flame",    d.difficulty,           "Schwierigkeit", c),
        ]
        for i, (ic, val, lbl, accent) in enumerate(stat_data):
            with stat_cols[i]:
                ac = accent or "var(--forest)"
                bg = f"color-mix(in srgb, {ac} 14%, white)" if accent else "var(--forest-pale)"
                st.markdown(f"""<div style="background:#fff;border-radius:12px;padding:16px 18px;
border:1px solid var(--stone-200);display:flex;flex-direction:column;gap:6px;font-family:var(--font);">
  <div style="width:34px;height:34px;border-radius:8px;background:{bg};display:grid;place-items:center;">
    {icon(ic, 18, ac)}
  </div>
  <div style="font-size:22px;font-weight:700;color:var(--stone-900);letter-spacing:-0.3px;margin-top:2px;">{val}</div>
  <div style="font-size:11.5px;color:var(--stone-600);font-weight:500;letter-spacing:0.3px;text-transform:uppercase;">{lbl}</div>
</div>""", unsafe_allow_html=True)

        # Route map
        st.markdown("""<div style="margin-top:16px;">
<div class="vr-section-title" style="margin-bottom:10px;">
  <h2 style="margin:0;font-size:18px;font-weight:700;color:var(--stone-900);">Veloroute</h2>
  <span style="font-size:12px;color:var(--stone-600);">In Forest Green eingezeichnet</span>
</div>""", unsafe_allow_html=True)
        _route_map(d)
        st.markdown("</div>", unsafe_allow_html=True)

        # Elevation profile
        st.markdown('<div style="margin-top:16px;">', unsafe_allow_html=True)
        _elevation_chart(d)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Right column ─────────────────────────────────────────────
    with col_right:
        # Weather
        st.markdown(f"""<div style="display:flex;align-items:baseline;justify-content:space-between;margin-bottom:10px;font-family:var(--font);">
  <h2 style="margin:0;font-size:18px;font-weight:700;color:var(--stone-900);">Wetter ab Ankunft</h2>
  <span style="font-size:12px;color:var(--stone-600);">Heute · ab {d.sbb.arrival}</span>
</div>""", unsafe_allow_html=True)
        _hourly_forecast(d)

        st.markdown('<div style="height:20px;"></div>', unsafe_allow_html=True)

        # SBB
        st.markdown("""<div style="display:flex;align-items:baseline;justify-content:space-between;margin-bottom:10px;font-family:var(--font);">
  <h2 style="margin:0;font-size:18px;font-weight:700;color:var(--stone-900);">Anreise mit SBB</h2>
  <span style="font-size:12px;color:var(--stone-600);">ÖV-Verbindung</span>
</div>""", unsafe_allow_html=True)
        _sbb_timeline(d)

        st.markdown('<div style="height:20px;"></div>', unsafe_allow_html=True)

        # CTAs
        st.button("Jetzt planen →", key="detail_plan", use_container_width=True, type="primary")
        st.button("↓ Route exportieren (GPX)", key="detail_gpx", use_container_width=True)
