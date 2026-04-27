"""Saved routes screen with GPX download."""
import streamlit as st
from data import (
    DESTINATIONS, DISCIPLINES, ROUTE_VARIANTS, SAVED_DEST_IDS,
    Destination, RouteVariant, generate_gpx, score_color,
)
from components import discipline_pill, icon


ROUTE_SILHOUETTE_PATHS = [
    "M4 24 Q14 8 30 18 T58 14 T76 22",
    "M4 18 Q18 28 34 16 T58 24 T76 12",
    "M4 22 Q12 14 26 22 T46 12 T66 24 T76 18",
    "M4 16 Q20 24 36 14 T62 22 T76 14",
]
START_Y = [24, 18, 22, 16]
END_Y   = [22, 12, 18, 14]


def _route_silhouette(seed: int, color: str) -> str:
    path = ROUTE_SILHOUETTE_PATHS[seed % len(ROUTE_SILHOUETTE_PATHS)]
    sy = START_Y[seed % 4]
    ey = END_Y[seed % 4]
    return f"""<svg width="80" height="32" viewBox="0 0 80 32" fill="none">
  <path d="{path}" stroke="{color}" stroke-width="2.2" stroke-linecap="round" fill="none"/>
  <circle cx="4" cy="{sy}" r="2" fill="#fff" stroke="{color}" stroke-width="1.6"/>
  <circle cx="76" cy="{ey}" r="2" fill="{color}"/>
</svg>"""


def _stat_box(value, label: str) -> str:
    return f"""<div style="background:#fff;border-radius:10px;padding:10px 16px;
border:1px solid var(--stone-200);min-width:92px;font-family:var(--font);">
  <div style="font-size:22px;font-weight:700;color:var(--stone-900);letter-spacing:-0.3px;line-height:1.1;">{value}</div>
  <div style="font-size:11px;color:var(--stone-600);font-weight:500;letter-spacing:0.3px;text-transform:uppercase;margin-top:2px;">{label}</div>
</div>"""


def render_route_row(route: RouteVariant, dest: Destination, idx: int) -> bool:
    """Render one route row. Returns True if user clicked download."""
    c = DISCIPLINES[dest.discipline]["color"]
    silhouette = _route_silhouette(idx, c)
    level_colors = {"Einfach": "#3A7D44", "Mittel": "#E07B39", "Anspruchsvoll": "#D94F4F"}
    lc = level_colors.get(route.level, "#5F5E5A")

    border_top = "border-top:1px solid var(--stone-200);" if idx > 0 else ""

    st.markdown(f"""<div style="{border_top}padding:16px 20px;font-family:var(--font);">
  <div style="display:grid;grid-template-columns:80px 1fr auto auto auto;gap:16px;align-items:center;">
    <div>{silhouette}</div>
    <div>
      <div style="font-size:14.5px;font-weight:600;color:var(--stone-900);">{route.name}</div>
      <div style="font-size:12px;color:var(--stone-600);font-weight:500;margin-top:2px;">
        {route.file} · {route.size} · gespeichert {route.date}
      </div>
    </div>
    <div style="display:flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:var(--stone-900);">
      {icon("ruler", 14, "var(--stone-600)")} {route.km} km
    </div>
    <div style="display:flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:var(--stone-900);">
      {icon("mountain", 14, "var(--stone-600)")} {route.hm} m
    </div>
    <div style="display:flex;align-items:center;gap:6px;font-size:13px;font-weight:600;">
      <span style="color:{lc};">{icon("flame", 14, lc)} {route.level}</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)

    btn_col1, btn_col2, _ = st.columns([1, 1, 4])
    with btn_col1:
        # GPX preview in expander
        with st.expander("Vorschau", expanded=False):
            gpx_content = generate_gpx(route, dest)
            st.code(gpx_content, language="xml")

    with btn_col2:
        gpx_bytes = generate_gpx(route, dest).encode("utf-8")
        return st.download_button(
            label="↓ GPX",
            data=gpx_bytes,
            file_name=route.file,
            mime="application/gpx+xml",
            key=f"dl_{route.id}",
            use_container_width=True,
        )
    return False


def render_saved(destinations: list[Destination], on_open) -> None:
    saved = [d for d in destinations if d.id in SAVED_DEST_IDS]
    groups = [(d, ROUTE_VARIANTS.get(d.id, [])) for d in saved if ROUTE_VARIANTS.get(d.id)]

    total_routes = sum(len(routes) for _, routes in groups)
    total_km = sum(r.km for _, routes in groups for r in routes)
    total_hm = sum(r.hm for _, routes in groups for r in routes)

    st.markdown("""<div style="background:var(--stone);min-height:calc(100vh - 64px);padding:32px;font-family:var(--font);">
<div style="max-width:1100px;margin:0 auto;">""", unsafe_allow_html=True)

    # Header
    col_title, col_stats = st.columns([2, 1.5])
    with col_title:
        st.markdown("""<div>
<div style="font-size:12px;color:var(--forest);font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">Bibliothek</div>
<h1 style="margin:4px 0 0;font-size:32px;font-weight:700;color:var(--stone-900);letter-spacing:-0.5px;">Gespeicherte Routen</h1>
<p style="margin:8px 0 0;font-size:14px;color:var(--stone-600);max-width:540px;line-height:1.5;">
  Lade deine geeigneten Routen als <strong style="color:var(--stone-900);">GPX-Datei</strong> herunter
  und übertrage sie auf dein Garmin, Wahoo oder die SchweizMobil-App.
</p>
</div>""", unsafe_allow_html=True)

    with col_stats:
        st.markdown(f"""<div style="display:flex;gap:12px;flex-wrap:wrap;padding-top:8px;">
{_stat_box(len(groups), "Destinationen")}
{_stat_box(total_routes, "Routen")}
{_stat_box(total_km, "Total km")}
{_stat_box(f"{total_hm:,}".replace(",", "'") + " m", "Total Hm")}
</div>""", unsafe_allow_html=True)

    st.markdown('<div style="height:20px;"></div>', unsafe_allow_html=True)

    # Tabs / quick filter bar + bulk download
    tab_col, action_col = st.columns([2, 1])
    with tab_col:
        st.markdown(f"""<div style="display:flex;align-items:center;padding:14px 20px;background:#fff;
border-radius:12px;border:1px solid var(--stone-200);gap:6px;">
  <span style="padding:7px 14px;border-radius:8px;background:var(--forest-pale);
  color:var(--forest-dark);font-size:13px;font-weight:600;">Alle · {total_routes}</span>
  <span style="padding:7px 14px;border-radius:8px;color:var(--stone-600);font-size:13px;font-weight:600;">Rennrad</span>
  <span style="padding:7px 14px;border-radius:8px;color:var(--stone-600);font-size:13px;font-weight:600;">Gravel</span>
  <span style="padding:7px 14px;border-radius:8px;color:var(--stone-600);font-size:13px;font-weight:600;">MTB</span>
</div>""", unsafe_allow_html=True)

    with action_col:
        st.markdown('<div style="padding-top:2px;">', unsafe_allow_html=True)
        # Build all GPX as a combined text for bulk download
        all_gpx = "\n\n".join(
            generate_gpx(r, d)
            for d, routes in groups
            for r in routes
        )
        st.download_button(
            "↓ Alle herunterladen",
            data=all_gpx.encode("utf-8"),
            file_name="velroute-alle-routen.gpx",
            mime="application/gpx+xml",
            key="dl_all",
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div style="height:16px;"></div>', unsafe_allow_html=True)

    # Destination groups
    for dest, routes in groups:
        c = DISCIPLINES[dest.discipline]["color"]
        pill_html = discipline_pill(dest.discipline)

        st.markdown(f"""<div style="background:#fff;border-radius:16px;border:1px solid var(--stone-200);
box-shadow:var(--shadow-card);overflow:hidden;margin-bottom:16px;">
  <div style="display:flex;align-items:center;gap:16px;padding:16px 20px;
  background:var(--stone);border-bottom:1px solid var(--stone-200);">
    <div style="width:56px;height:56px;border-radius:10px;background-image:url({dest.image});
    background-size:cover;background-position:center;flex-shrink:0;"></div>
    <div style="flex:1;min-width:0;">
      <div style="display:flex;align-items:center;gap:10px;margin-bottom:4px;">
        <h3 style="margin:0;font-size:18px;font-weight:700;color:var(--stone-900);letter-spacing:-0.2px;">{dest.name}</h3>
        {pill_html}
      </div>
      <div style="font-size:12.5px;color:var(--stone-600);font-weight:500;">
        Kanton {dest.canton} · {len(routes)} Route{"n" if len(routes) > 1 else ""} · zuletzt gespeichert {routes[0].date}
      </div>
    </div>
  </div>""", unsafe_allow_html=True)

        # Route rows
        for i, route in enumerate(routes):
            render_route_row(route, dest, i)

        # Open destination button
        btn_c1, btn_c2, _ = st.columns([1, 1, 4])
        with btn_c1:
            if st.button(f"Details öffnen →", key=f"saved_open_{dest.id}"):
                on_open(dest)
        with btn_c2:
            all_dest_gpx = "\n\n".join(generate_gpx(r, dest) for r in routes)
            st.download_button(
                "↓ Alle als ZIP",
                data=all_dest_gpx.encode("utf-8"),
                file_name=f"{dest.id}-alle-routen.gpx",
                mime="application/gpx+xml",
                key=f"dl_all_{dest.id}",
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # Footer: more routes hint
    st.markdown("""<div style="margin-top:8px;padding:20px 24px;background:var(--forest-pale);
border:1px dashed var(--forest-light);border-radius:14px;display:flex;align-items:center;gap:16px;font-family:var(--font);">
  <div style="width:44px;height:44px;border-radius:12px;background:#fff;border:1px solid var(--forest-light);
  display:grid;place-items:center;font-size:20px;flex-shrink:0;">❤️</div>
  <div style="flex:1;">
    <div style="font-size:14px;font-weight:700;color:var(--stone-900);">Mehr Routen entdecken?</div>
    <div style="font-size:13px;color:var(--stone-600);margin-top:2px;">Speichere weitere Touren mit dem Herz-Icon auf der Detailseite — sie erscheinen hier.</div>
  </div>
</div>""", unsafe_allow_html=True)

    if st.button("🔍 Destinationen entdecken", key="saved_discover"):
        on_open(destinations[0])

    st.markdown("</div></div>", unsafe_allow_html=True)
