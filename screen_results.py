"""Results screen: filter sidebar + real Folium map + destination cards."""
import streamlit as st
import folium
from streamlit_folium import st_folium
from data import DESTINATIONS, DISCIPLINES, Destination, score_color
from components import (
    card_stacked_html, card_horizontal_html, discipline_pill,
    weather_chip_html, sbb_summary_html, score_breakdown_html, icon,
)

# Geographic coordinates for each destination
DEST_COORDS: dict[str, tuple[float, float]] = {
    "lavaux":      (46.5197, 6.6323),   # Cully
    "emmental":    (47.0553, 7.6271),   # Burgdorf
    "lenzerheide": (46.7272, 9.5561),
    "aare":        (46.8838, 7.5658),   # Münsingen
    "engadin":     (46.4988, 9.8372),   # St. Moritz
    "jura":        (47.2530, 7.1730),   # Saignelégier
}
BERN = (46.9481, 7.4474)

DISCIPLINE_COLORS = {
    "road":   "#3A7D44",
    "gravel": "#E07B39",
    "mtb":    "#4A9EBC",
}


def _build_map(destinations: list[Destination], height: int = 520) -> folium.Map:
    m = folium.Map(
        location=[46.80, 8.20],
        zoom_start=7,
        tiles="CartoDB positron",
        prefer_canvas=True,
    )

    # Origin — Bern HB
    folium.Marker(
        location=BERN,
        icon=folium.DivIcon(html="""
<div style="background:#3A7D44;color:#fff;font-size:11px;font-weight:700;
padding:4px 8px;border-radius:20px;border:2px solid #fff;white-space:nowrap;
box-shadow:0 2px 8px rgba(0,0,0,0.25);font-family:Inter,sans-serif;">
📍 Bern HB
</div>""", icon_size=(90, 30), icon_anchor=(45, 15)),
        tooltip="Bern HB · Abfahrtsort",
    ).add_to(m)

    for d in destinations:
        coords = DEST_COORDS.get(d.id)
        if not coords:
            continue
        color = DISCIPLINE_COLORS.get(d.discipline, "#3A7D44")
        sc = score_color(d.score)

        # SBB connection line (dashed red)
        folium.PolyLine(
            locations=[BERN, coords],
            color="#EB0000",
            weight=2,
            dash_array="8 5",
            opacity=0.65,
            tooltip=f"SBB: Bern → {d.name} ({d.sbb.duration})",
        ).add_to(m)

        # Destination marker
        transfers_txt = "Direkt" if d.sbb.transfers == 0 else f"{d.sbb.transfers} Umstieg{'e' if d.sbb.transfers > 1 else ''}"
        popup_html = f"""
<div style="font-family:Inter,sans-serif;min-width:180px;padding:4px;">
  <div style="font-size:15px;font-weight:700;color:#2C2C2A;margin-bottom:4px;">{d.name}</div>
  <div style="display:inline-block;padding:2px 8px;border-radius:999px;background:color-mix(in srgb,{color} 15%,white);
  color:{color};font-size:11px;font-weight:600;border:1px solid {color};margin-bottom:8px;">{DISCIPLINES[d.discipline]['label']}</div>
  <div style="font-size:12px;color:#5F5E5A;line-height:1.6;">
    <b style="color:{sc};">Score {d.score}</b> · {d.difficulty}<br/>
    🚆 <b>{d.sbb.departure}</b> → {d.sbb.arrival} ({d.sbb.duration})<br/>
    {transfers_txt} · Kt. {d.canton}<br/>
    📏 {d.distance_km} km · ⛰ {d.elevation_m} m
  </div>
</div>"""

        folium.Marker(
            location=coords,
            icon=folium.DivIcon(
                html=f"""<div style="background:#fff;border:2px solid {color};border-radius:20px;
padding:3px 9px;font-size:11px;font-weight:700;color:{sc};white-space:nowrap;
box-shadow:0 2px 8px rgba(0,0,0,0.18);font-family:Inter,sans-serif;">
{d.score} · {d.name}
</div>""",
                icon_size=(120, 26),
                icon_anchor=(60, 13),
            ),
            popup=folium.Popup(popup_html, max_width=240),
            tooltip=f"{d.name} · Score {d.score} · {d.sbb.duration}",
        ).add_to(m)

    return m


def _parse_travel_minutes(s: str) -> int:
    s = s.strip()
    if "h" in s:
        parts = s.replace("min", "").split("h")
        return int(parts[0].strip()) * 60 + (int(parts[1].strip()) if parts[1].strip() else 0)
    if "min" in s:
        return int(s.replace("min", "").strip())
    return 999


def _render_filter_sidebar(filters: dict) -> dict:
    updated = dict(filters)

    st.markdown("### Filter")

    # Disziplin
    st.markdown("**Disziplin**")
    new_discs = list(filters["disciplines"])
    for did, d in DISCIPLINES.items():
        checked = st.checkbox(d["label"], value=did in new_discs, key=f"filter_disc_{did}")
        if checked and did not in new_discs:
            new_discs.append(did)
        elif not checked and did in new_discs:
            new_discs.remove(did)
    updated["disciplines"] = new_discs
    st.divider()

    # Reisezeit ÖV
    st.markdown("**Reisezeit ÖV**")
    travel_max = st.slider("Max. Reisezeit (min)", 30, 300, filters["travelMax"],
                           step=15, key="filter_travel", label_visibility="collapsed")
    m = travel_max
    label = f"{m} min" if m < 60 else (f"{m//60} h" if m % 60 == 0 else f"{m//60} h {m%60} min")
    st.caption(f"Max: **{label}**")
    updated["travelMax"] = travel_max
    st.divider()

    # Distanz
    st.markdown("**Distanz**")
    dist = st.slider("Distanz (km)", 0, 200, (filters["distMin"], filters["distMax"]),
                     step=5, key="filter_dist", label_visibility="collapsed")
    st.caption(f"{dist[0]}–{dist[1]} km")
    updated["distMin"], updated["distMax"] = dist
    st.divider()

    # Schwierigkeit
    st.markdown("**Schwierigkeit**")
    new_diffs = list(filters["difficulties"])
    for lvl in ["Einfach", "Mittel", "Anspruchsvoll"]:
        val = st.checkbox(lvl, value=lvl in new_diffs, key=f"filter_diff_{lvl}")
        if val and lvl not in new_diffs:
            new_diffs.append(lvl)
        elif not val and lvl in new_diffs:
            new_diffs.remove(lvl)
    updated["difficulties"] = new_diffs
    st.divider()

    # Mindest-Score
    st.markdown("**Mindest-Score**")
    score_min = st.slider("Score", 0, 100, filters["scoreMin"], step=5,
                          key="filter_score", label_visibility="collapsed")
    st.caption(f"Min: **{score_min}**")
    updated["scoreMin"] = score_min

    return updated


def render_results(destinations: list[Destination], card_variant: str, on_pick,
                   ml_scores: dict[str, int] | None = None) -> None:
    if "filters" not in st.session_state:
        st.session_state.filters = {
            "disciplines":  ["road", "gravel", "mtb"],
            "travelMax":    240,
            "distMin":      0,
            "distMax":      200,
            "difficulties": ["Einfach", "Mittel", "Anspruchsvoll"],
            "scoreMin":     0,
        }
    if "sort" not in st.session_state:
        st.session_state.sort = "score"

    # 3-column layout: sidebar | map | cards
    col_filter, col_map, col_cards = st.columns([1, 1.6, 2], gap="small")

    # ── Filter sidebar ───────────────────────────────────────────
    with col_filter:
        st.session_state.filters = _render_filter_sidebar(st.session_state.filters)

    # Apply filters
    f = st.session_state.filters
    filtered = [
        d for d in destinations
        if d.discipline in f["disciplines"]
        and f["distMin"] <= d.distance_km <= f["distMax"]
        and d.difficulty in f["difficulties"]
        and d.score >= f["scoreMin"]
        and _parse_travel_minutes(d.sbb.duration) <= f["travelMax"]
    ]
    sort_key = st.session_state.sort
    if sort_key == "score":
        # ML scores take priority when available
        filtered.sort(key=lambda d: (ml_scores or {}).get(d.id, d.score), reverse=True)
    elif sort_key == "distance":
        filtered.sort(key=lambda d: d.distance_km)
    elif sort_key == "travel":
        filtered.sort(key=lambda d: _parse_travel_minutes(d.sbb.duration))

    # ── Map ──────────────────────────────────────────────────────
    with col_map:
        st.markdown("""<div style="font-size:12px;color:#3A7D44;font-weight:600;letter-spacing:0.4px;
text-transform:uppercase;margin-bottom:6px;">Karte · ÖV-Verbindungen ab Bern HB</div>""",
                    unsafe_allow_html=True)
        folium_map = _build_map(filtered)
        st_folium(folium_map, height=540, use_container_width=True, returned_objects=[])

    # ── Card list ────────────────────────────────────────────────
    with col_cards:
        # Sort bar
        st.markdown(f"""<div style="margin-bottom:8px;">
<h2 style="margin:0;font-size:20px;font-weight:700;color:#2C2C2A;">{len(filtered)} Destinationen für dich</h2>
<div style="font-size:12px;color:#5F5E5A;margin-top:2px;">Sa, 12. April · Abfahrt 09:00 · Bern</div>
</div>""", unsafe_allow_html=True)

        sort_cols = st.columns([1, 1, 1, 2])
        sort_opts = [("score", "Score"), ("travel", "Reisezeit"), ("distance", "Distanz")]
        for i, (sid, label) in enumerate(sort_opts):
            with sort_cols[i]:
                if st.button(label, key=f"sort_{sid}",
                             type="primary" if st.session_state.sort == sid else "secondary",
                             use_container_width=True):
                    st.session_state.sort = sid
                    st.rerun()

        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

        if not filtered:
            st.info("🔍 Keine Destinationen gefunden — passe die Filter an.")
            return

        def _ml_badge(d: Destination) -> str:
            if not ml_scores or d.id not in ml_scores:
                return ""
            ml = ml_scores[d.id]
            delta = ml - d.score
            ml_c = score_color(ml)
            sign = "+" if delta > 0 else ""
            delta_c = "#3A7D44" if delta > 0 else ("#D94F4F" if delta < 0 else "#5F5E5A")
            return (
                f'<div style="background:#F0F7F1;border:1px solid #C8E6CB;border-radius:8px;'
                f'padding:5px 12px;margin:5px 0 8px;font-family:var(--font);font-size:12px;'
                f'display:flex;align-items:center;gap:10px;">'
                f'<span style="font-size:10px;font-weight:700;color:#3A7D44;'
                f'text-transform:uppercase;letter-spacing:0.4px;">🤖 ML-Score</span>'
                f'<span style="font-size:17px;font-weight:700;color:{ml_c};">{ml}</span>'
                f'<span style="color:{delta_c};font-weight:600;">{sign}{delta} vs. Basis</span>'
                f'</div>'
            )

        if card_variant == "horizontal":
            for d in filtered:
                st.markdown(card_horizontal_html(d), unsafe_allow_html=True)
                st.markdown(_ml_badge(d), unsafe_allow_html=True)
                c1, c2 = st.columns([3, 1])
                with c2:
                    if st.button("Details →", key=f"pick_{d.id}", use_container_width=True, type="primary"):
                        on_pick(d)
                with st.expander(f"Score-Details: {d.name} ({d.score})", expanded=False):
                    st.markdown(score_breakdown_html(d), unsafe_allow_html=True)
                st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
        else:
            pairs = [filtered[i:i+2] for i in range(0, len(filtered), 2)]
            for pair in pairs:
                cols = st.columns(2, gap="medium")
                for j, d in enumerate(pair):
                    with cols[j]:
                        st.markdown(card_stacked_html(d), unsafe_allow_html=True)
                        st.markdown(_ml_badge(d), unsafe_allow_html=True)
                        if st.button("Details →", key=f"pick_{d.id}",
                                     use_container_width=True, type="primary"):
                            on_pick(d)
                        with st.expander(f"Score: {d.score}", expanded=False):
                            st.markdown(score_breakdown_html(d), unsafe_allow_html=True)
