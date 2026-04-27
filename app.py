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

# ── Session state initialisation ─────────────────────────────────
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


# ── Navigation helpers ───────────────────────────────────────────
def go_home():
    st.session_state.screen = "home"

def go_results():
    st.session_state.screen = "results"

def go_detail(dest: Destination):
    st.session_state.picked = dest
    st.session_state.screen = "detail"

def go_saved():
    st.session_state.screen = "saved"


# ── Top navigation ───────────────────────────────────────────────
nav_active = "results" if st.session_state.screen == "detail" else st.session_state.screen

nav_items = [
    ("home",    "Entdecken"),
    ("results", "Destinationen"),
    ("saved",   "Gespeichert"),
]


def _nav_link(nid: str, label: str, active: str) -> str:
    cls = "active" if active == nid else ""
    return f'<button class="vr-nav-link {cls}" onclick="">{label}</button>'


# Use a horizontal layout for the nav bar
st.markdown(f"""<div class="vr-nav">
  <div style="display:flex;align-items:center;gap:10px;">
    <svg width="28" height="28" viewBox="0 0 32 32" fill="none">
      <circle cx="16" cy="16" r="15" stroke="#3A7D44" stroke-width="1.75"/>
      <path d="M10 21l3-7 3 4 4-9" stroke="#3A7D44" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="10" cy="21" r="1.6" fill="#3A7D44"/>
      <circle cx="20" cy="9" r="1.6" fill="#3A7D44"/>
    </svg>
    <span style="font-size:18px;font-weight:700;color:#2C2C2A;letter-spacing:-0.2px;">VeloRoute</span>
  </div>
  <div class="vr-nav-spacer"></div>
  <div style="display:flex;align-items:center;gap:8px;padding:8px 14px;background:var(--stone);border-radius:999px;font-size:13px;color:var(--stone-600);font-weight:500;">
    📍 {st.session_state.form.get("location", "Standort: Bern")}
  </div>
  <div class="vr-nav-avatar">JM</div>
</div>""", unsafe_allow_html=True)

# Navigation buttons in a row below the nav bar using columns
nav_cols = st.columns([1, 1, 1, 6])
with nav_cols[0]:
    if st.button("Entdecken",      key="nav_home",    type="primary" if nav_active == "home" else "secondary", use_container_width=True):
        go_home(); st.rerun()
with nav_cols[1]:
    if st.button("Destinationen",  key="nav_results", type="primary" if nav_active == "results" else "secondary", use_container_width=True):
        go_results(); st.rerun()
with nav_cols[2]:
    if st.button("Gespeichert",    key="nav_saved",   type="primary" if nav_active == "saved" else "secondary", use_container_width=True):
        go_saved(); st.rerun()

# ── Tweaks panel in sidebar ──────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Tweaks")
    st.markdown("---")

    st.markdown("**Hero-Layout (Home)**")
    hero_v = st.radio("Hero-Layout", ["overlay", "split"],
                      index=0 if st.session_state.hero_variant == "overlay" else 1,
                      key="tweak_hero", label_visibility="collapsed",
                      format_func=lambda x: "Overlay" if x == "overlay" else "Split")
    st.session_state.hero_variant = hero_v

    st.markdown("**Card-Layout (Results)**")
    card_v = st.radio("Card-Layout", ["stacked", "horizontal"],
                      index=0 if st.session_state.card_variant == "stacked" else 1,
                      key="tweak_card", label_visibility="collapsed",
                      format_func=lambda x: "Stacked" if x == "stacked" else "Horizontal")
    st.session_state.card_variant = card_v

    st.markdown("**Nutzer-Level**")
    level_v = st.radio("Level", ["anfaenger", "mittel", "profi"],
                       index=["anfaenger", "mittel", "profi"].index(
                           st.session_state.form.get("level", "mittel")),
                       key="tweak_level", label_visibility="collapsed",
                       format_func=lambda x: {"anfaenger": "Anfänger", "mittel": "Mittel", "profi": "Profi"}[x])
    st.session_state.form["level"] = level_v

    st.markdown("---")
    st.markdown("**Screen-Sprung**")
    if st.button("→ Home",              key="jump_home"):    go_home();                        st.rerun()
    if st.button("→ Ergebnisliste",     key="jump_results"): go_results();                     st.rerun()
    if st.button("→ Destination Detail",key="jump_detail"):  go_detail(DESTINATIONS[0]);       st.rerun()
    if st.button("→ Gespeichert",       key="jump_saved"):   go_saved();                       st.rerun()

# ── Screen rendering ─────────────────────────────────────────────
screen = st.session_state.screen

def _nav_to_results():
    go_results()
    st.rerun()

def _nav_to_detail(d: Destination):
    go_detail(d)
    st.rerun()

def _nav_to_home():
    go_home()
    st.rerun()

def _nav_to_saved():
    go_saved()
    st.rerun()


if screen == "home":
    from screen_home import render_home
    updated = render_home(
        form=st.session_state.form,
        hero_variant=st.session_state.hero_variant,
        on_submit=_nav_to_results,
        on_pick=_nav_to_detail,
    )
    st.session_state.form.update(updated)

elif screen == "results":
    from screen_results import render_results
    render_results(
        destinations=DESTINATIONS,
        card_variant=st.session_state.card_variant,
        on_pick=_nav_to_detail,
    )

elif screen == "detail":
    dest = st.session_state.picked or DESTINATIONS[0]
    from screen_detail import render_detail
    render_detail(dest=dest, on_back=_nav_to_results)

elif screen == "saved":
    from screen_saved import render_saved
    render_saved(
        destinations=DESTINATIONS,
        on_open=_nav_to_detail,
    )
