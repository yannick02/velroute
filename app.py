"""VeloRoute — SwissVeloSpots Streamlit App.

Run with:  streamlit run app.py
"""
import streamlit as st
from styles import inject_css
from data import DESTINATIONS, Destination

st.set_page_config(
    page_title="VeloRoute · SwissVeloSpots",
    page_icon="🚴",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()

# Extra CSS: hide sidebar toggle and clean up padding globally
st.markdown("""<style>
/* Remove top padding so nav sits flush */
section[data-testid="stMain"] > div:first-child {
    padding-top: 0 !important;
}
/* Remove Streamlit's default side paddings */
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}
/* Nav button styles */
div[data-testid="stHorizontalBlock"] button[kind="secondary"] {
    background: transparent !important;
    border: none !important;
    color: #5F5E5A !important;
    font-weight: 600 !important;
}
div[data-testid="stHorizontalBlock"] button[kind="primary"] {
    background: #F0F7F1 !important;
    color: #2E6337 !important;
    border: none !important;
    font-weight: 600 !important;
}
/* Streamlit folium iframe height fix */
iframe { display: block; }
</style>""", unsafe_allow_html=True)

# ── Session state ───────────────────────────────────────────────────
if "screen" not in st.session_state:
    st.session_state.screen = "home"
if "picked" not in st.session_state:
    st.session_state.picked = None
if "form" not in st.session_state:
    st.session_state.form = {
        "location":   "Bern HB",
        "date":       "Sa, 12. April",
        "time":       "09:00",
        "maxTravel":  "120",
        "discipline": "road",
        "level":      "mittel",
    }
if "hero_variant" not in st.session_state:
    st.session_state.hero_variant = "overlay"
if "card_variant" not in st.session_state:
    st.session_state.card_variant = "stacked"
if "destinations" not in st.session_state:
    st.session_state.destinations = DESTINATIONS


# ── Navigation helpers ──────────────────────────────────────────────
def go(screen: str, dest: Destination | None = None):
    st.session_state.screen = screen
    if dest is not None:
        st.session_state.picked = dest


# ── Top navigation bar ──────────────────────────────────────────────
nav_active = "results" if st.session_state.screen == "detail" else st.session_state.screen

with st.container():
    st.markdown("""<div style="background:#fff;border-bottom:1px solid #EAE8E2;padding:0 24px;
height:60px;display:flex;align-items:center;gap:16px;">
  <div style="display:flex;align-items:center;gap:8px;">
    <svg width="26" height="26" viewBox="0 0 32 32" fill="none">
      <circle cx="16" cy="16" r="15" stroke="#3A7D44" stroke-width="1.75"/>
      <path d="M10 21l3-7 3 4 4-9" stroke="#3A7D44" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="10" cy="21" r="1.6" fill="#3A7D44"/>
      <circle cx="20" cy="9" r="1.6" fill="#3A7D44"/>
    </svg>
    <span style="font-size:17px;font-weight:700;color:#2C2C2A;letter-spacing:-0.2px;">VeloRoute</span>
  </div>
</div>""", unsafe_allow_html=True)

    nav_cols = st.columns([1, 1, 1, 4, 1])
    with nav_cols[0]:
        if st.button("Entdecken", key="nav_home",
                     type="primary" if nav_active == "home" else "secondary",
                     use_container_width=True):
            go("home"); st.rerun()
    with nav_cols[1]:
        if st.button("Destinationen", key="nav_results",
                     type="primary" if nav_active == "results" else "secondary",
                     use_container_width=True):
            go("results"); st.rerun()
    with nav_cols[2]:
        if st.button("Gespeichert", key="nav_saved",
                     type="primary" if nav_active == "saved" else "secondary",
                     use_container_width=True):
            go("saved"); st.rerun()
    with nav_cols[4]:
        st.markdown(f"""<div style="display:flex;align-items:center;gap:6px;justify-content:flex-end;
padding:4px 0;font-size:12px;color:#5F5E5A;font-weight:500;">
📍 {st.session_state.form.get('location','Bern HB')}
<div style="width:32px;height:32px;border-radius:999px;background:#C8E6CB;
display:inline-flex;align-items:center;justify-content:center;
color:#2E6337;font-weight:700;font-size:12px;margin-left:8px;">JM</div>
</div>""", unsafe_allow_html=True)

# ── Sidebar: tweaks ─────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Tweaks")
    st.divider()

    st.markdown("**Hero-Layout (Home)**")
    st.session_state.hero_variant = st.radio(
        "Hero", ["overlay", "split"], index=0 if st.session_state.hero_variant == "overlay" else 1,
        key="tweak_hero", label_visibility="collapsed",
        format_func=lambda x: "Overlay" if x == "overlay" else "Split",
    )

    st.markdown("**Card-Layout (Results)**")
    st.session_state.card_variant = st.radio(
        "Card", ["stacked", "horizontal"],
        index=0 if st.session_state.card_variant == "stacked" else 1,
        key="tweak_card", label_visibility="collapsed",
        format_func=lambda x: "Stacked" if x == "stacked" else "Horizontal",
    )

    # ── ML section ───────────────────────────────────────────────
    use_ml = st.toggle("🤖 ML-Empfehlungen", value=True, key="use_ml",
                        help="Personalisierte Scores via Gradient Boosting")
    if use_ml:
        from ml.features import UserContext
        ctx = UserContext(
            discipline=st.session_state.form.get("discipline", "road"),
            level=st.session_state.form.get("level", "mittel"),
            max_travel=int(st.session_state.form.get("maxTravel", 120)),
        )
        from ml.streamlit_ui import render_ml_sidebar
        render_ml_sidebar(ctx)
    st.session_state["use_ml"] = use_ml

    st.markdown("**SBB Live-Daten**")
    use_live_sbb = st.toggle("Live SBB API", value=False, key="live_sbb",
                              help="Verbindungen live von transport.opendata.ch abrufen")

    st.divider()
    st.markdown("**Screen-Sprung**")
    if st.button("→ Home",               key="jump_home"):    go("home");                        st.rerun()
    if st.button("→ Ergebnisliste",      key="jump_results"): go("results");                     st.rerun()
    if st.button("→ Destination Detail", key="jump_detail"):  go("detail", DESTINATIONS[0]);     st.rerun()
    if st.button("→ Gespeichert",        key="jump_saved"):   go("saved");                       st.rerun()

# ── SBB data enrichment ─────────────────────────────────────────────
destinations = DESTINATIONS
if st.session_state.get("live_sbb", False):
    with st.spinner("SBB-Verbindungen werden geladen…"):
        try:
            from sbb_api import enrich_destinations
            destinations = enrich_destinations(
                DESTINATIONS, st.session_state.form.get("location", "Bern HB")
            )
            st.session_state.destinations = destinations
        except Exception:
            destinations = DESTINATIONS
else:
    destinations = DESTINATIONS

# ── Screen rendering ────────────────────────────────────────────────
screen = st.session_state.screen

if screen == "home":
    from screen_home import render_home
    updated = render_home(
        form=st.session_state.form,
        hero_variant=st.session_state.hero_variant,
        on_submit=lambda: (go("results"), st.rerun()),
        on_pick=lambda d: (go("detail", d), st.rerun()),
    )
    st.session_state.form.update(updated)

elif screen == "results":
    from screen_results import render_results
    ml_scores: dict[str, int] = {}
    if st.session_state.get("use_ml", True):
        try:
            from ml.streamlit_ui import get_service
            from ml.features import UserContext
            ctx = UserContext(
                discipline=st.session_state.form.get("discipline", "road"),
                level=st.session_state.form.get("level", "mittel"),
                max_travel=int(st.session_state.form.get("maxTravel", 120)),
            )
            svc = get_service()
            for scored in svc.rank(destinations, ctx):
                ml_scores[scored.destination.id] = scored.ml_score
        except Exception:
            pass
    render_results(
        destinations=destinations,
        card_variant=st.session_state.card_variant,
        on_pick=lambda d: (go("detail", d), st.rerun()),
        ml_scores=ml_scores,
    )

elif screen == "detail":
    from screen_detail import render_detail
    render_detail(
        dest=st.session_state.picked or destinations[0],
        on_back=lambda: (go("results"), st.rerun()),
    )

elif screen == "saved":
    from screen_saved import render_saved
    render_saved(
        destinations=destinations,
        on_open=lambda d: (go("detail", d), st.rerun()),
    )
