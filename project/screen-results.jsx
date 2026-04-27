// VeloRoute — Results screen (desktop)
// Layout: filter sidebar (280px) | map | card list
// Two card variants: "stacked" (image top) and "horizontal" (image side)

const FilterSidebar = ({ filters, setFilters, count }) => (
  <aside style={{
    width: 280, flexShrink: 0, padding: "24px 24px 32px",
    background: "#fff", borderRight: "1px solid var(--stone-200)",
    height: "calc(100vh - 64px)", overflowY: "auto", position: "sticky", top: 64,
  }}>
    <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4 }}>
      <Icon name="filter" size={16} color="var(--stone-600)" strokeWidth={2}/>
      <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 600, letterSpacing: 0.4, textTransform: "uppercase" }}>Filter</div>
    </div>
    <div style={{ fontSize: 13, color: "var(--stone-600)", marginBottom: 22 }}>
      <span style={{ color: "var(--stone-900)", fontWeight: 700, fontSize: 22 }}>{count}</span> Destinationen gefunden
    </div>

    <FilterGroup title="Disziplin">
      {Object.entries(window.VR_DISCIPLINES).map(([id, d]) => {
        const active = filters.disciplines.includes(id);
        return (
          <button key={id} onClick={() => {
            const next = active ? filters.disciplines.filter((x) => x !== id) : [...filters.disciplines, id];
            setFilters({ ...filters, disciplines: next });
          }} style={{
            display: "flex", alignItems: "center", gap: 10,
            padding: "8px 10px", borderRadius: 8, width: "100%",
            border: 0, cursor: "pointer", textAlign: "left",
            background: active ? `color-mix(in srgb, ${d.color} 10%, white)` : "transparent",
          }}>
            <span style={{
              width: 14, height: 14, borderRadius: 4,
              border: `2px solid ${active ? d.color : "var(--stone-400)"}`,
              background: active ? d.color : "transparent",
              display: "grid", placeItems: "center",
            }}>{active && <span style={{ color: "#fff", fontSize: 9, fontWeight: 800 }}>✓</span>}</span>
            <span style={{ fontSize: 13.5, color: "var(--stone-900)", fontWeight: 500, flex: 1 }}>{d.label}</span>
          </button>
        );
      })}
    </FilterGroup>

    <FilterGroup title="Reisezeit ÖV">
      <SliderRow label="Max. Reisezeit" value={filters.travelMax} unit="min" min={30} max={240} step={15}
        onChange={(v) => setFilters({ ...filters, travelMax: v })}/>
    </FilterGroup>

    <FilterGroup title="Distanz">
      <SliderRow label="Min." value={filters.distMin} unit="km" min={0} max={100} step={5}
        onChange={(v) => setFilters({ ...filters, distMin: v })}/>
      <SliderRow label="Max." value={filters.distMax} unit="km" min={10} max={200} step={5}
        onChange={(v) => setFilters({ ...filters, distMax: v })}/>
    </FilterGroup>

    <FilterGroup title="Schwierigkeit">
      {["Einfach", "Mittel", "Anspruchsvoll"].map((lvl) => {
        const active = filters.difficulties.includes(lvl);
        return (
          <button key={lvl} onClick={() => {
            const next = active ? filters.difficulties.filter((x) => x !== lvl) : [...filters.difficulties, lvl];
            setFilters({ ...filters, difficulties: next });
          }} style={{
            display: "block", padding: "6px 12px", borderRadius: 999,
            border: active ? "1.5px solid var(--forest)" : "1.5px solid var(--stone-200)",
            background: active ? "var(--forest-pale)" : "#fff",
            color: active ? "var(--forest-dark)" : "var(--stone-600)",
            fontSize: 12.5, fontWeight: 600, cursor: "pointer", marginRight: 6, marginBottom: 6,
          }}>{lvl}</button>
        );
      })}
    </FilterGroup>

    <FilterGroup title="Mindest-Score">
      <SliderRow label="Score" value={filters.scoreMin} unit="" min={0} max={100} step={5}
        onChange={(v) => setFilters({ ...filters, scoreMin: v })}/>
    </FilterGroup>
  </aside>
);

const FilterGroup = ({ title, children }) => (
  <div style={{ marginBottom: 20, paddingBottom: 18, borderBottom: "1px solid var(--stone-200)" }}>
    <div style={{ fontSize: 12.5, fontWeight: 700, color: "var(--stone-900)", marginBottom: 10, letterSpacing: 0.1 }}>{title}</div>
    {children}
  </div>
);

const SliderRow = ({ label, value, unit, min, max, step, onChange }) => (
  <div style={{ marginBottom: 8 }}>
    <div style={{ display: "flex", justifyContent: "space-between", fontSize: 12, color: "var(--stone-600)", marginBottom: 4 }}>
      <span>{label}</span>
      <span style={{ fontWeight: 600, color: "var(--stone-900)" }}>{value} {unit}</span>
    </div>
    <input type="range" min={min} max={max} step={step} value={value}
      onChange={(e) => onChange(Number(e.target.value))}
      style={{ width: "100%", accentColor: "var(--forest)" }}/>
  </div>
);

// ── Map placeholder with pins ──────────────────────────────────
const MapView = ({ destinations, hovered, onHover, onPick }) => {
  // Approximate geographic positions on a Switzerland-shaped canvas.
  // Origin: Bern. Coordinates are % within the SVG viewBox.
  const ORIGIN = { x: 38, y: 52, label: "Bern HB" };
  // Major SBB hubs used as transfer points
  const HUBS = {
    zurich:    { x: 60, y: 36, label: "Zürich HB" },
    lausanne:  { x: 22, y: 64, label: "Lausanne" },
    chur:      { x: 78, y: 50, label: "Chur" },
    biel:      { x: 36, y: 42, label: "Biel/Bienne" },
  };
  const positions = {
    lavaux:      { x: 18, y: 70, via: ["lausanne"] },
    emmental:    { x: 46, y: 48, via: [] },
    lenzerheide: { x: 80, y: 56, via: ["zurich", "chur"] },
    aare:        { x: 40, y: 44, via: [] },
    engadin:     { x: 86, y: 64, via: ["zurich", "chur"] },
    jura:        { x: 26, y: 32, via: ["biel"] },
  };
  // SBB-red lines from origin → (hubs) → destination
  const buildPath = (dest) => {
    const stops = [ORIGIN, ...dest.via.map((h) => HUBS[h]), { x: dest.x, y: dest.y }];
    let path = `M ${stops[0].x} ${stops[0].y}`;
    for (let i = 1; i < stops.length; i++) {
      const a = stops[i - 1], b = stops[i];
      const cx = (a.x + b.x) / 2, cy = (a.y + b.y) / 2 - 2; // gentle arc
      path += ` Q ${cx} ${cy}, ${b.x} ${b.y}`;
    }
    return { path, stops };
  };

  return (
    <div style={{
      position: "sticky", top: 64, height: "calc(100vh - 64px)",
      background: "linear-gradient(180deg, #E8EFE2 0%, #D8E5D0 100%)",
      overflow: "hidden", borderRight: "1px solid var(--stone-200)",
    }}>
      {/* Switzerland-shaped land + topology */}
      <svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" style={{
        position: "absolute", inset: 0, width: "100%", height: "100%",
      }}>
        <defs>
          <pattern id="grid" width="5" height="5" patternUnits="userSpaceOnUse">
            <path d="M 5 0 L 0 0 0 5" fill="none" stroke="rgba(58,125,68,0.10)" strokeWidth="0.1"/>
          </pattern>
          <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation="0.4"/>
          </filter>
        </defs>
        {/* faint grid */}
        <rect width="100" height="100" fill="url(#grid)"/>

        {/* Switzerland silhouette (approximate) */}
        <path d="M8,38 L14,30 L22,26 L32,24 L42,22 L50,20 L58,22 L66,22 L74,26 L82,30 L88,36 L92,42 L94,50 L92,58 L88,64 L84,68 L78,72 L70,76 L62,80 L54,82 L46,82 L38,80 L30,76 L22,72 L16,66 L12,58 L10,50 L8,44 Z"
          fill="#F0F4EC" stroke="rgba(58,125,68,0.20)" strokeWidth="0.3"/>

        {/* Topographic shading — alps in south */}
        <path d="M40,68 Q56,72 72,70 Q84,68 90,62 Q88,72 78,76 Q60,80 44,76 Q34,72 40,68 Z"
          fill="rgba(180,178,169,0.30)"/>
        <path d="M58,66 Q70,68 80,66" stroke="rgba(95,94,90,0.25)" strokeWidth="0.4" fill="none"/>
        <path d="M64,70 Q74,72 84,70" stroke="rgba(95,94,90,0.20)" strokeWidth="0.4" fill="none"/>

        {/* Major Swiss lakes */}
        {/* Genfersee */}
        <ellipse cx="18" cy="70" rx="8" ry="2.4" fill="rgba(74,158,188,0.55)" transform="rotate(-15 18 70)"/>
        {/* Neuenburgersee */}
        <ellipse cx="28" cy="44" rx="5" ry="1.6" fill="rgba(74,158,188,0.55)" transform="rotate(-25 28 44)"/>
        {/* Bielersee */}
        <ellipse cx="33" cy="40" rx="3" ry="1" fill="rgba(74,158,188,0.55)" transform="rotate(-35 33 40)"/>
        {/* Vierwaldstättersee */}
        <ellipse cx="54" cy="48" rx="4" ry="1.5" fill="rgba(74,158,188,0.55)" transform="rotate(20 54 48)"/>
        {/* Zürichsee */}
        <ellipse cx="62" cy="40" rx="4" ry="1.2" fill="rgba(74,158,188,0.55)" transform="rotate(-30 62 40)"/>
        {/* Bodensee */}
        <ellipse cx="74" cy="28" rx="6" ry="1.6" fill="rgba(74,158,188,0.55)" transform="rotate(15 74 28)"/>

        {/* Rivers */}
        <path d="M18,70 Q28,60 38,52" stroke="rgba(74,158,188,0.45)" strokeWidth="0.4" fill="none"/>
        <path d="M38,52 Q44,46 54,48" stroke="rgba(74,158,188,0.45)" strokeWidth="0.4" fill="none"/>

        {/* SBB connection lines: origin → destination */}
        {destinations.map((d) => {
          const pos = positions[d.id]; if (!pos) return null;
          const { path } = buildPath(pos);
          const isHovered = hovered === d.id;
          return (
            <g key={`line-${d.id}`}>
              {/* base line */}
              <path d={path} stroke="#EB0000" strokeWidth={isHovered ? 1.2 : 0.7}
                strokeDasharray="1.6 1.2" fill="none" strokeLinecap="round"
                opacity={isHovered ? 1 : 0.55}
                style={{ transition: "all 200ms ease" }}/>
            </g>
          );
        })}

        {/* Transfer hub dots (shown when their lines are active) */}
        {Object.entries(HUBS).map(([id, h]) => {
          const used = destinations.some((d) => positions[d.id]?.via.includes(id));
          if (!used) return null;
          return (
            <g key={`hub-${id}`}>
              <circle cx={h.x} cy={h.y} r="0.9" fill="#fff" stroke="#EB0000" strokeWidth="0.4"/>
              <text x={h.x + 1.4} y={h.y + 0.6} fontSize="2.1" fill="var(--stone-600)"
                fontFamily="Inter" fontWeight="500">{h.label}</text>
            </g>
          );
        })}

        {/* Origin marker */}
        <g>
          <circle cx={ORIGIN.x} cy={ORIGIN.y} r="2.6" fill="var(--forest)" stroke="#fff" strokeWidth="0.8"/>
          <circle cx={ORIGIN.x} cy={ORIGIN.y} r="1" fill="#fff"/>
          <rect x={ORIGIN.x + 3} y={ORIGIN.y - 2.4} width="14" height="4" rx="1" fill="#fff" stroke="var(--stone-200)" strokeWidth="0.2"/>
          <text x={ORIGIN.x + 4.5} y={ORIGIN.y + 0.6} fontSize="2.4" fill="var(--stone-900)" fontFamily="Inter" fontWeight="700">{ORIGIN.label}</text>
        </g>
      </svg>

      {/* Destination pins as HTML overlays for interactivity */}
      {destinations.map((d) => {
        const p = positions[d.id]; if (!p) return null;
        const c = window.VR_DISCIPLINES[d.discipline].color;
        const isHovered = hovered === d.id;
        return (
          <button key={d.id} onMouseEnter={() => onHover(d.id)} onMouseLeave={() => onHover(null)}
            onClick={() => onPick(d)}
            style={{
              position: "absolute", left: `${p.x}%`, top: `${p.y}%`,
              transform: "translate(-50%, -100%)", padding: 0, border: 0,
              background: "transparent", cursor: "pointer", zIndex: isHovered ? 10 : 2,
            }}>
            <div style={{
              padding: "5px 10px 5px 7px", borderRadius: 999,
              background: "#fff", border: `2px solid ${c}`,
              boxShadow: isHovered ? "0 8px 24px rgba(44,44,42,0.28)" : "0 2px 8px rgba(44,44,42,0.18)",
              display: "flex", alignItems: "center", gap: 6,
              transform: isHovered ? "scale(1.10)" : "scale(1)",
              transition: "transform 160ms ease, box-shadow 160ms ease",
              whiteSpace: "nowrap",
            }}>
              <span style={{ width: 7, height: 7, borderRadius: 999, background: c }}/>
              <span style={{ fontSize: 12, fontWeight: 700, color: "var(--stone-900)" }}>{d.score}</span>
              <span style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 500 }}>· {d.name}</span>
              <span style={{ fontSize: 10.5, color: "var(--stone-400)", fontWeight: 500 }}>{d.sbb.duration}</span>
            </div>
            <div style={{
              width: 0, height: 0, margin: "0 auto",
              borderLeft: "5px solid transparent", borderRight: "5px solid transparent",
              borderTop: `7px solid ${c}`, marginTop: -1,
            }}/>
          </button>
        );
      })}

      {/* Legend */}
      <div style={{
        position: "absolute", top: 16, left: 16, padding: "10px 14px",
        background: "rgba(255,255,255,0.95)", borderRadius: 10,
        fontSize: 11.5, color: "var(--stone-900)", fontWeight: 500, lineHeight: 1.7,
        boxShadow: "0 2px 8px rgba(44,44,42,0.10)", backdropFilter: "blur(6px)",
        border: "1px solid var(--stone-200)",
      }}>
        <div style={{ fontSize: 10.5, fontWeight: 700, color: "var(--stone-600)", letterSpacing: 0.4, textTransform: "uppercase", marginBottom: 6 }}>Karte</div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ width: 10, height: 10, borderRadius: 999, background: "var(--forest)", border: "2px solid #fff", outline: "1px solid var(--stone-400)" }}/>
          Standort
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <svg width="20" height="4"><line x1="0" y1="2" x2="20" y2="2" stroke="#EB0000" strokeWidth="1.5" strokeDasharray="3 2"/></svg>
          SBB-Verbindung
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ width: 8, height: 8, borderRadius: 999, background: "#fff", border: "1.5px solid #EB0000" }}/>
          Umsteige-Hub
        </div>
      </div>

      {/* map controls */}
      <div style={{ position: "absolute", top: 16, right: 16, display: "flex", flexDirection: "column", gap: 8 }}>
        {["+", "−"].map((s, i) => (
          <button key={i} style={{
            width: 36, height: 36, borderRadius: 8, background: "#fff",
            border: "1px solid var(--stone-200)", cursor: "pointer",
            fontSize: 18, fontWeight: 600, color: "var(--stone-900)",
            boxShadow: "0 2px 6px rgba(44,44,42,0.10)",
          }}>{s}</button>
        ))}
      </div>
      <div style={{
        position: "absolute", bottom: 16, left: 16, padding: "6px 12px",
        background: "rgba(255,255,255,0.92)", borderRadius: 8,
        fontSize: 10.5, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.2,
        backdropFilter: "blur(6px)",
      }}>Schweiz · ÖV-Verbindungen ab Bern HB · Daten illustrativ</div>
    </div>
  );
};

// ── Card variant A: stacked (image top) ───────────────────────
const CardStacked = ({ d, onPick, onScore, hovered, onHover, scoreOpenId }) => {
  const c = window.VR_DISCIPLINES[d.discipline].color;
  return (
    <article
      onMouseEnter={() => onHover(d.id)} onMouseLeave={() => onHover(null)}
      onClick={() => onPick(d)}
      style={{
        position: "relative", background: "#fff", borderRadius: "var(--r-card)",
        border: hovered ? `1.5px solid ${c}` : "1px solid var(--stone-200)",
        boxShadow: hovered ? "var(--shadow-card-hover)" : "var(--shadow-card)",
        cursor: "pointer", transition: "all 160ms ease", overflow: "visible",
        zIndex: scoreOpenId === d.id ? 40 : 1,
      }}>
      <div style={{
        height: 180, backgroundImage: `url(${d.image})`,
        backgroundSize: "cover", backgroundPosition: "center",
        borderRadius: "14px 14px 0 0",
      }}/>
      <div style={{ position: "absolute", top: 12, left: 12, zIndex: 2 }}>
        <DisciplinePill discipline={d.discipline} />
      </div>
      <div style={{ position: "absolute", top: 12, right: 12, zIndex: 20 }}>
        <ScoreBadge value={d.score} breakdown={d.breakdown} size="md"
          onInfo={() => onScore(d.id)}/>
        {scoreOpenId === d.id && (
          <ScoreDetailPopover destination={d} onClose={() => onScore(null)}/>
        )}
      </div>
      <div style={{ padding: 18 }}>
        <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between" }}>
          <h3 style={{ margin: 0, fontSize: 19, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.2 }}>{d.name}</h3>
          <span style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500 }}>Kanton {d.canton}</span>
        </div>
        <div style={{ marginTop: 12, display: "flex", flexWrap: "wrap", gap: 8 }}>
          <WeatherChip weather={d.weather} arrival={d.arrival}/>
          <SbbSummary sbb={d.sbb}/>
        </div>
        <div style={{
          marginTop: 14, paddingTop: 14, borderTop: "1px solid var(--stone-200)",
          display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 8, fontSize: 12.5,
        }}>
          <Stat icon="ruler" value={`${d.distance_km} km`} label="Distanz"/>
          <Stat icon="mountain" value={`${d.elevation_m} m`} label="Höhe"/>
          <Stat icon="flame" value={d.difficulty} label="Level"/>
        </div>
        <p style={{
          margin: "14px 0 0", fontSize: 13, fontStyle: "italic",
          color: "var(--stone-600)", lineHeight: 1.55,
        }}>{d.reason}</p>
      </div>
    </article>
  );
};

// ── Card variant B: horizontal (image left) ───────────────────
const CardHorizontal = ({ d, onPick, onScore, hovered, onHover, scoreOpenId }) => {
  const c = window.VR_DISCIPLINES[d.discipline].color;
  return (
    <article
      onMouseEnter={() => onHover(d.id)} onMouseLeave={() => onHover(null)}
      onClick={() => onPick(d)}
      style={{
        position: "relative", background: "#fff", borderRadius: "var(--r-card)",
        border: hovered ? `1.5px solid ${c}` : "1px solid var(--stone-200)",
        boxShadow: hovered ? "var(--shadow-card-hover)" : "var(--shadow-card)",
        cursor: "pointer", transition: "all 160ms ease",
        display: "grid", gridTemplateColumns: "200px 1fr", overflow: "visible",
        zIndex: scoreOpenId === d.id ? 40 : 1,
      }}>
      <div style={{
        backgroundImage: `url(${d.image})`, backgroundSize: "cover", backgroundPosition: "center",
        borderRadius: "14px 0 0 14px", position: "relative", minHeight: 200,
      }}>
        <div style={{ position: "absolute", top: 12, left: 12, zIndex: 2 }}>
          <DisciplinePill discipline={d.discipline} />
        </div>
      </div>
      <div style={{ padding: "18px 18px 16px", position: "relative" }}>
        <div style={{ position: "absolute", top: 14, right: 14, zIndex: 20 }}>
          <ScoreBadge value={d.score} breakdown={d.breakdown} size="md"
            onInfo={() => onScore(d.id)}/>
          {scoreOpenId === d.id && (
            <ScoreDetailPopover destination={d} onClose={() => onScore(null)}/>
          )}
        </div>
        <div style={{ paddingRight: 80 }}>
          <h3 style={{ margin: 0, fontSize: 19, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.2 }}>{d.name}</h3>
          <div style={{ fontSize: 12.5, color: "var(--stone-600)", fontWeight: 500, marginTop: 2 }}>Kanton {d.canton}</div>
        </div>
        <div style={{ marginTop: 12, display: "flex", flexWrap: "wrap", gap: 8 }}>
          <WeatherChip weather={d.weather} arrival={d.arrival}/>
          <SbbSummary sbb={d.sbb}/>
        </div>
        <div style={{
          marginTop: 12, display: "flex", gap: 18, fontSize: 12.5,
          paddingTop: 12, borderTop: "1px solid var(--stone-200)",
        }}>
          <Stat icon="ruler" value={`${d.distance_km} km`} label="Distanz"/>
          <Stat icon="mountain" value={`${d.elevation_m} m`} label="Höhe"/>
          <Stat icon="flame" value={d.difficulty} label="Level"/>
          <Stat icon="clock" value={d.duration} label="Dauer"/>
        </div>
        <p style={{
          margin: "10px 0 0", fontSize: 12.5, fontStyle: "italic",
          color: "var(--stone-600)", lineHeight: 1.5,
        }}>{d.reason}</p>
      </div>
    </article>
  );
};

const Stat = ({ icon, value, label }) => (
  <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
    <span style={{ display: "inline-flex", alignItems: "center", gap: 5, color: "var(--stone-900)", fontWeight: 600 }}>
      <Icon name={icon} size={14} color="var(--stone-600)"/> {value}
    </span>
    <span style={{ fontSize: 11, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.2, textTransform: "uppercase" }}>{label}</span>
  </div>
);

// ── Sort bar ───────────────────────────────────────────────────
const SortBar = ({ sort, setSort, count }) => (
  <div style={{
    display: "flex", alignItems: "center", justifyContent: "space-between",
    padding: "0 0 16px",
  }}>
    <div>
      <h2 style={{ margin: 0, fontSize: 22, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.3 }}>
        {count} Destinationen für dich
      </h2>
      <div style={{ fontSize: 13, color: "var(--stone-600)", marginTop: 4 }}>
        Sortiert nach Score · Bern → ganze Schweiz · Sa, 12. April · Abfahrt 09:00
      </div>
    </div>
    <div style={{ display: "flex", gap: 6, padding: 4, background: "var(--stone)", borderRadius: 10 }}>
      {[
        { id: "score", label: "Score" },
        { id: "travel", label: "Reisezeit" },
        { id: "distance", label: "Distanz" },
      ].map((s) => (
        <button key={s.id} onClick={() => setSort(s.id)} style={{
          padding: "8px 14px", borderRadius: 7, border: 0, cursor: "pointer",
          background: sort === s.id ? "#fff" : "transparent",
          color: sort === s.id ? "var(--stone-900)" : "var(--stone-600)",
          fontSize: 13, fontWeight: 600,
          boxShadow: sort === s.id ? "0 1px 2px rgba(44,44,42,0.10)" : "none",
        }}>{s.label}</button>
      ))}
    </div>
  </div>
);

const ResultsScreen = ({ destinations, onPick, cardVariant }) => {
  const [filters, setFilters] = React.useState({
    disciplines: ["road", "gravel", "mtb"],
    travelMax: 240,
    distMin: 0, distMax: 200,
    difficulties: ["Einfach", "Mittel", "Anspruchsvoll"],
    scoreMin: 0,
  });
  const [sort, setSort] = React.useState("score");
  const [hovered, setHovered] = React.useState(null);
  const [scoreOpenId, setScoreOpenId] = React.useState(null);

  const filtered = destinations
    .filter((d) => filters.disciplines.includes(d.discipline))
    .filter((d) => d.distance_km >= filters.distMin && d.distance_km <= filters.distMax)
    .filter((d) => filters.difficulties.includes(d.difficulty))
    .filter((d) => d.score >= filters.scoreMin)
    .sort((a, b) => {
      if (sort === "score") return b.score - a.score;
      if (sort === "distance") return a.distance_km - b.distance_km;
      if (sort === "travel") return a.sbb.duration.localeCompare(b.sbb.duration);
      return 0;
    });

  const Card = cardVariant === "horizontal" ? CardHorizontal : CardStacked;
  const gridCols = cardVariant === "horizontal" ? "1fr" : "1fr 1fr";

  return (
    <div data-screen-label="02 Results" style={{
      display: "grid", gridTemplateColumns: "280px 1.1fr 1.4fr", minHeight: "calc(100vh - 64px)",
    }}>
      <FilterSidebar filters={filters} setFilters={setFilters} count={filtered.length}/>
      <MapView destinations={filtered} hovered={hovered} onHover={setHovered} onPick={onPick}/>
      <main style={{ padding: "24px 28px 48px", overflowY: "auto" }}>
        <SortBar sort={sort} setSort={setSort} count={filtered.length}/>
        <div style={{ display: "grid", gridTemplateColumns: gridCols, gap: 16 }} onClick={() => setScoreOpenId(null)}>
          {filtered.map((d) => (
            <Card key={d.id} d={d} onPick={onPick} onScore={setScoreOpenId}
              hovered={hovered === d.id} onHover={setHovered} scoreOpenId={scoreOpenId}/>
          ))}
        </div>
      </main>
    </div>
  );
};

window.ResultsScreen = ResultsScreen;
