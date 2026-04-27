// Shared UI bits used across all VeloRoute screens.

const sharedStyles = {
  card: {
    background: "#fff",
    borderRadius: "var(--r-card)",
    boxShadow: "var(--shadow-card)",
    border: "1px solid var(--stone-200)",
    overflow: "hidden",
  },
};

// ── Score color helper ──────────────────────────────────────────
const scoreColor = (s) => {
  if (s >= 80) return "var(--score-ideal)";
  if (s >= 60) return "var(--score-good)";
  if (s >= 40) return "var(--score-mid)";
  return "var(--score-poor)";
};
const scoreLabel = (s) => {
  if (s >= 80) return "Ideal";
  if (s >= 60) return "Gut";
  if (s >= 40) return "Mittel";
  return "Ungünstig";
};

// ── Discipline pill ─────────────────────────────────────────────
const DisciplinePill = ({ discipline, size = "sm" }) => {
  const d = window.VR_DISCIPLINES[discipline];
  const padding = size === "sm" ? "4px 10px" : "6px 14px";
  const fontSize = size === "sm" ? 12 : 13;
  return (
    <span style={{
      display: "inline-flex", alignItems: "center", gap: 6,
      padding, borderRadius: "var(--r-pill)",
      background: `color-mix(in srgb, ${d.color} 14%, white)`,
      color: d.color, fontWeight: 600, fontSize, letterSpacing: 0.1,
      border: `1px solid color-mix(in srgb, ${d.color} 24%, transparent)`,
    }}>
      <span style={{ width: 6, height: 6, borderRadius: 999, background: d.color }} />
      {d.label}
    </span>
  );
};

// ── Score badge with info button ────────────────────────────────
const ScoreBadge = ({ value, breakdown, size = "md", onInfo }) => {
  const color = scoreColor(value);
  const dim = size === "lg" ? 88 : size === "md" ? 64 : 48;
  const fontSize = size === "lg" ? 30 : size === "md" ? 22 : 18;

  return (
    <div style={{ position: "relative", display: "inline-block" }}>
      <div style={{
        width: dim, height: dim, borderRadius: "50%",
        background: "#fff",
        border: `3px solid ${color}`,
        display: "grid", placeItems: "center",
        fontSize, fontWeight: 700, color,
        boxShadow: "0 4px 12px rgba(44,44,42,0.10)",
        fontFamily: "var(--font)",
      }}>{value}</div>
      <button
        onClick={(e) => { e.stopPropagation(); onInfo && onInfo(); }}
        title="Score-Details"
        style={{
          position: "absolute", top: -4, right: -4,
          width: 22, height: 22, borderRadius: 999,
          border: `1.5px solid ${color}`, background: "#fff",
          color, cursor: "pointer", padding: 0,
          display: "grid", placeItems: "center",
          boxShadow: "0 2px 6px rgba(44,44,42,0.12)",
        }}
      >
        <Icon name="info" size={12} strokeWidth={2.2} />
      </button>
    </div>
  );
};

// ── Score detail popover ───────────────────────────────────────
const ScoreDetailPopover = ({ destination, onClose, anchor = "right" }) => {
  if (!destination) return null;
  const b = destination.breakdown;
  const rows = [
    { label: "Wetter zur Ankunft", val: b.weather, weight: 35, icon: "sun" },
    { label: "Routen-Eignung", val: b.route, weight: 30, icon: "trail" },
    { label: "Reisezeit ÖV", val: b.travel, weight: 20, icon: "train" },
    { label: "Beliebtheit", val: b.popularity, weight: 15, icon: "heart" },
  ];
  return (
    <div onClick={(e) => e.stopPropagation()} style={{
      position: "absolute", [anchor]: 0, top: "calc(100% + 12px)",
      width: 340, background: "#fff",
      borderRadius: 14, border: "1px solid var(--stone-200)",
      boxShadow: "var(--shadow-pop)", padding: 18, zIndex: 50,
    }}>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 14 }}>
        <div>
          <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.4, textTransform: "uppercase" }}>Score-Aufschlüsselung</div>
          <div style={{ fontSize: 18, fontWeight: 700, color: "var(--stone-900)", marginTop: 2 }}>
            {destination.name}
            <span style={{ marginLeft: 8, fontSize: 14, color: scoreColor(destination.score) }}>{destination.score} · {scoreLabel(destination.score)}</span>
          </div>
        </div>
        <button onClick={onClose} aria-label="Schliessen" style={{
          width: 28, height: 28, borderRadius: 999, border: "1px solid var(--stone-200)",
          background: "var(--stone)", cursor: "pointer", display: "grid", placeItems: "center", color: "var(--stone-600)"
        }}><Icon name="close" size={14} /></button>
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap: 12 }}>
        {rows.map((r) => (
          <div key={r.label}>
            <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", fontSize: 13, marginBottom: 6 }}>
              <span style={{ display: "inline-flex", alignItems: "center", gap: 8, color: "var(--stone-900)", fontWeight: 500 }}>
                <Icon name={r.icon} size={15} color="var(--stone-600)" />
                {r.label}
                <span style={{ color: "var(--stone-400)", fontWeight: 500, fontSize: 11 }}>×{r.weight}%</span>
              </span>
              <span style={{ fontWeight: 600, color: scoreColor(r.val) }}>{r.val}</span>
            </div>
            <div style={{ height: 6, background: "var(--stone-200)", borderRadius: 999, overflow: "hidden" }}>
              <div style={{ width: `${r.val}%`, height: "100%", background: scoreColor(r.val), borderRadius: 999 }} />
            </div>
          </div>
        ))}
      </div>
      <div style={{ marginTop: 14, padding: 12, background: "var(--forest-pale)", borderRadius: 10, fontSize: 12.5, color: "var(--stone-600)", fontStyle: "italic", lineHeight: 1.5 }}>
        {destination.reason}
      </div>
    </div>
  );
};

// ── Weather chip ───────────────────────────────────────────────
const WeatherChip = ({ weather, arrival, compact = false }) => (
  <span style={{
    display: "inline-flex", alignItems: "center", gap: 8,
    padding: compact ? "4px 10px" : "6px 12px",
    background: "var(--sky-light)", color: "var(--sky)",
    borderRadius: "var(--r-pill)", fontSize: 12.5, fontWeight: 600,
  }}>
    <Icon name={weather.icon} size={15} color="var(--sky)" strokeWidth={2}/>
    <span style={{ color: "var(--stone-900)", fontWeight: 600 }}>{weather.temp}°</span>
    {arrival && <span style={{ color: "var(--stone-600)", fontWeight: 500 }}>· {arrival}</span>}
    <span style={{ color: "var(--sky)", fontWeight: 500 }}>· {weather.rain}%</span>
  </span>
);

// ── SBB inline summary ─────────────────────────────────────────
const SbbSummary = ({ sbb }) => (
  <span style={{ display: "inline-flex", alignItems: "center", gap: 8, color: "var(--stone-600)", fontSize: 13, fontWeight: 500 }}>
    <span style={{
      display: "inline-grid", placeItems: "center", width: 22, height: 22,
      background: "#EB0000", color: "#fff", fontWeight: 800, fontSize: 9.5, borderRadius: 4, letterSpacing: 0.4,
    }}>SBB</span>
    {sbb.duration} · {sbb.transfers === 0 ? "Direkt" : `${sbb.transfers} Umstieg${sbb.transfers > 1 ? "e" : ""}`}
  </span>
);

// ── Top navigation (desktop) ───────────────────────────────────
const TopNav = ({ active, onNav, location }) => (
  <header style={{
    height: 64, background: "#fff", borderBottom: "1px solid var(--stone-200)",
    display: "flex", alignItems: "center", padding: "0 32px", gap: 32,
    position: "sticky", top: 0, zIndex: 30,
  }}>
    <button onClick={() => onNav("home")} style={{
      display: "flex", alignItems: "center", gap: 10, background: "none", border: 0, cursor: "pointer", padding: 0,
    }}>
      <Icon name="logo" size={28} color="var(--forest)" />
      <span style={{ fontSize: 18, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.2 }}>VeloRoute</span>
    </button>
    <nav style={{ display: "flex", gap: 4, marginLeft: 12 }}>
      {[
        { id: "home", label: "Entdecken" },
        { id: "results", label: "Destinationen" },
        { id: "saved", label: "Gespeichert" },
      ].map((item) => (
        <button key={item.id} onClick={() => onNav(item.id)} style={{
          padding: "8px 14px", borderRadius: 8, border: 0, cursor: "pointer",
          background: active === item.id ? "var(--forest-pale)" : "transparent",
          color: active === item.id ? "var(--forest-dark)" : "var(--stone-600)",
          fontSize: 14, fontWeight: 600,
        }}>{item.label}</button>
      ))}
    </nav>
    <div style={{ flex: 1 }} />
    <div style={{
      display: "flex", alignItems: "center", gap: 8, padding: "8px 14px",
      background: "var(--stone)", borderRadius: 999, fontSize: 13, color: "var(--stone-600)", fontWeight: 500,
    }}>
      <Icon name="navigation" size={14} color="var(--forest)" />
      {location || "Standort: Bern"}
    </div>
    <div style={{
      width: 36, height: 36, borderRadius: 999, background: "var(--forest-light)",
      display: "grid", placeItems: "center", color: "var(--forest-dark)", fontWeight: 700, fontSize: 13,
    }}>JM</div>
  </header>
);

// ── Discipline icon (ridable bike with discipline-specific cue) ─
const DisciplineGlyph = ({ discipline, size = 18, color }) => {
  const d = window.VR_DISCIPLINES[discipline];
  const c = color || d.color;
  return <Icon name="bike" size={size} color={c} strokeWidth={2}/>;
};

Object.assign(window, {
  scoreColor, scoreLabel,
  DisciplinePill, ScoreBadge, ScoreDetailPopover,
  WeatherChip, SbbSummary, TopNav, DisciplineGlyph,
});
