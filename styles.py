GLOBAL_CSS = """
<style>
/* Design tokens */
:root {
  --forest: #3A7D44;
  --forest-dark: #2E6337;
  --forest-light: #C8E6CB;
  --forest-pale: #F0F7F1;
  --sunset: #E07B39;
  --sunset-light: #FAD9C2;
  --sunset-pale: #FDF3EC;
  --stone: #F7F5F0;
  --stone-200: #EAE8E2;
  --stone-400: #B4B2A9;
  --stone-600: #5F5E5A;
  --stone-900: #2C2C2A;
  --sky: #4A9EBC;
  --sky-light: #D8EEF5;
  --road: #3A7D44;
  --gravel: #E07B39;
  --mtb: #4A9EBC;
  --font: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --r-card: 14px;
  --r-pill: 999px;
  --shadow-card: 0 1px 2px rgba(44,44,42,0.04), 0 8px 24px rgba(44,44,42,0.06);
  --shadow-card-hover: 0 2px 4px rgba(44,44,42,0.06), 0 16px 32px rgba(44,44,42,0.10);
}

/* Reset Streamlit defaults */
[data-testid="stAppViewContainer"] {
  background: var(--stone) !important;
  font-family: var(--font) !important;
}
[data-testid="stHeader"] { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
.block-container {
  padding: 0 !important;
  max-width: 100% !important;
}

/* Top nav */
.vr-nav {
  position: sticky;
  top: 0;
  z-index: 100;
  background: #fff;
  border-bottom: 1px solid var(--stone-200);
  padding: 0 32px;
  height: 64px;
  display: flex;
  align-items: center;
  gap: 32px;
  font-family: var(--font);
  box-shadow: 0 1px 0 var(--stone-200);
}
.vr-nav-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  cursor: pointer;
  border: none;
  background: none;
  padding: 0;
}
.vr-nav-logo span {
  font-size: 18px;
  font-weight: 700;
  color: var(--stone-900);
  letter-spacing: -0.2px;
}
.vr-nav-links {
  display: flex;
  gap: 4px;
  margin-left: 12px;
}
.vr-nav-link {
  padding: 8px 14px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  font-family: var(--font);
  transition: all 120ms ease;
  text-decoration: none;
}
.vr-nav-link.active {
  background: var(--forest-pale);
  color: var(--forest-dark);
}
.vr-nav-link:not(.active) {
  background: transparent;
  color: var(--stone-600);
}
.vr-nav-link:not(.active):hover {
  background: var(--stone);
}
.vr-nav-spacer { flex: 1; }
.vr-nav-location {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  background: var(--stone);
  border-radius: 999px;
  font-size: 13px;
  color: var(--stone-600);
  font-weight: 500;
}
.vr-nav-avatar {
  width: 36px;
  height: 36px;
  border-radius: 999px;
  background: var(--forest-light);
  display: grid;
  place-items: center;
  color: var(--forest-dark);
  font-weight: 700;
  font-size: 13px;
}

/* Cards */
.vr-card {
  background: #fff;
  border-radius: var(--r-card);
  box-shadow: var(--shadow-card);
  border: 1px solid var(--stone-200);
  overflow: hidden;
}
.vr-card:hover {
  box-shadow: var(--shadow-card-hover);
}

/* Discipline pill */
.vr-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: var(--r-pill);
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.1px;
}
.vr-pill .dot {
  width: 6px;
  height: 6px;
  border-radius: 999px;
}

/* Score badge */
.vr-score {
  display: grid;
  place-items: center;
  border-radius: 50%;
  background: #fff;
  font-weight: 700;
  border: 3px solid;
  box-shadow: 0 4px 12px rgba(44,44,42,0.10);
}

/* Stat tile */
.vr-stat-tile {
  background: #fff;
  border-radius: 12px;
  padding: 16px 18px;
  border: 1px solid var(--stone-200);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

/* Form inputs */
.vr-input-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #fff;
  border: 1.5px solid var(--stone-200);
  border-radius: 8px;
  padding: 12px 14px;
}
.vr-input-wrap input {
  flex: 1;
  border: 0;
  outline: 0;
  font-size: 14px;
  font-weight: 500;
  color: var(--stone-900);
  font-family: var(--font);
  background: transparent;
}
.vr-label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  color: var(--stone-600);
  margin-bottom: 6px;
  letter-spacing: 0.3px;
  text-transform: uppercase;
}

/* Section title */
.vr-section-title {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  margin-bottom: 10px;
}
.vr-section-title h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 700;
  color: var(--stone-900);
  letter-spacing: -0.2px;
}
.vr-section-title span {
  font-size: 12px;
  color: var(--stone-600);
  font-weight: 500;
}

/* SBB badge */
.vr-sbb-badge {
  display: inline-grid;
  place-items: center;
  width: 32px;
  height: 22px;
  background: #EB0000;
  color: #fff;
  font-weight: 800;
  font-size: 11px;
  border-radius: 4px;
  letter-spacing: 0.4px;
}

/* Weather chip */
.vr-weather {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  background: var(--sky-light);
  color: var(--sky);
  border-radius: var(--r-pill);
  font-size: 12.5px;
  font-weight: 600;
}

/* Button styles */
.vr-btn-primary {
  padding: 16px 20px;
  border-radius: 10px;
  background: var(--forest);
  color: #fff;
  border: none;
  cursor: pointer;
  font-size: 15px;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  box-shadow: 0 4px 14px rgba(58,125,68,0.30);
  font-family: var(--font);
  width: 100%;
}
.vr-btn-ghost {
  padding: 13px 22px;
  border-radius: 10px;
  cursor: pointer;
  background: transparent;
  color: var(--forest-dark);
  font-size: 14px;
  font-weight: 600;
  border: 1.5px solid var(--forest-light);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  font-family: var(--font);
  width: 100%;
}

/* Hourly forecast */
.vr-hourly {
  background: var(--sky-light);
  border-radius: 14px;
  padding: 18px 20px;
  display: flex;
  align-items: stretch;
  gap: 4px;
  overflow-x: auto;
}
.vr-hourly-item {
  flex: 1;
  min-width: 72px;
  text-align: center;
  padding: 8px 4px;
  border-radius: 10px;
}
.vr-hourly-item.current {
  background: rgba(255,255,255,0.7);
}

/* Filter sidebar */
.vr-filter-group {
  margin-bottom: 20px;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--stone-200);
}
.vr-filter-group-title {
  font-size: 12.5px;
  font-weight: 700;
  color: var(--stone-900);
  margin-bottom: 10px;
  letter-spacing: 0.1px;
}

/* Trending card */
.vr-trend-card {
  border: 1px solid var(--stone-200);
  border-radius: 14px;
  overflow: hidden;
  background: #fff;
  cursor: pointer;
  box-shadow: var(--shadow-card);
  transition: box-shadow 120ms ease, transform 120ms ease;
  text-align: left;
  width: 100%;
  padding: 0;
}
.vr-trend-card:hover {
  box-shadow: var(--shadow-card-hover);
  transform: translateY(-1px);
}

/* GPX row */
.vr-gpx-row {
  display: grid;
  grid-template-columns: 80px 1fr auto auto auto auto;
  gap: 16px;
  align-items: center;
  padding: 16px 20px;
}

/* Overlay chips */
.vr-overlay-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  border-radius: 999px;
  background: rgba(255,255,255,0.18);
  color: #fff;
  font-size: 12.5px;
  font-weight: 600;
  border: 1px solid rgba(255,255,255,0.28);
  backdrop-filter: blur(6px);
}

/* Streamlit widget overrides */
div[data-testid="stSlider"] > label { display: none; }
div[data-testid="stCheckbox"] > label span { font-size: 13px !important; }

/* Scroll fix */
[data-testid="stMainBlockContainer"] {
  padding: 0 !important;
}
</style>
"""


def inject_css() -> None:
    import streamlit as st
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
