// VeloRoute — Destination Detail screen (desktop)

const HourlyForecast = ({ baseTemp, baseRain, baseIcon }) => {
  const hours = ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"];
  const icons = [baseIcon, baseIcon, "sun", "sun", "partly", "partly", "cloud", "cloud"];
  const temps = [baseTemp, baseTemp + 1, baseTemp + 2, baseTemp + 3, baseTemp + 2, baseTemp + 1, baseTemp, baseTemp - 1];
  const rain = [baseRain, baseRain, Math.max(0, baseRain - 5), 0, 5, 10, 10, 15];
  return (
    <div style={{
      background: "var(--sky-light)", borderRadius: 14, padding: "18px 20px",
      display: "flex", alignItems: "stretch", gap: 4, overflowX: "auto",
    }}>
      {hours.map((h, i) => (
        <div key={h} style={{
          flex: 1, minWidth: 72, textAlign: "center", padding: "8px 4px",
          borderRadius: 10, background: i === 0 ? "rgba(255,255,255,0.7)" : "transparent",
        }}>
          <div style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 600, letterSpacing: 0.2 }}>{h}</div>
          <div style={{ margin: "8px 0 4px", display: "grid", placeItems: "center" }}>
            <Icon name={icons[i]} size={22} color="var(--sky)" strokeWidth={1.8}/>
          </div>
          <div style={{ fontSize: 15, fontWeight: 700, color: "var(--stone-900)" }}>{temps[i]}°</div>
          <div style={{ fontSize: 11, color: "var(--sky)", fontWeight: 600, marginTop: 2 }}>{rain[i]}%</div>
        </div>
      ))}
    </div>
  );
};

const SbbTimeline = ({ sbb }) => (
  <div style={{ background: "#fff", borderRadius: 14, padding: 22, border: "1px solid var(--stone-200)" }}>
    <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 16 }}>
      <span style={{
        display: "inline-grid", placeItems: "center", width: 32, height: 22,
        background: "#EB0000", color: "#fff", fontWeight: 800, fontSize: 11, borderRadius: 4, letterSpacing: 0.4,
      }}>SBB</span>
      <div style={{ fontSize: 15, fontWeight: 700, color: "var(--stone-900)" }}>ÖV-Verbindung</div>
      <div style={{ marginLeft: "auto", fontSize: 12.5, color: "var(--stone-600)", fontWeight: 500 }}>
        {sbb.duration} · {sbb.transfers === 0 ? "Direkt" : `${sbb.transfers} Umstieg${sbb.transfers > 1 ? "e" : ""}`}
      </div>
    </div>
    <div style={{ display: "grid", gridTemplateColumns: "auto 1fr auto", gap: 16, alignItems: "center" }}>
      <div style={{ textAlign: "right" }}>
        <div style={{ fontSize: 22, fontWeight: 700, color: "var(--stone-900)" }}>{sbb.departure}</div>
        <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500 }}>Bern HB</div>
      </div>
      <div style={{ position: "relative", height: 32 }}>
        <div style={{ position: "absolute", top: 14, left: 6, right: 6, height: 4, background: "var(--sky-light)", borderRadius: 999 }}/>
        <div style={{ position: "absolute", top: 14, left: 6, width: "60%", height: 4, background: "var(--sky)", borderRadius: 999 }}/>
        <div style={{ position: "absolute", top: 8, left: 0, width: 16, height: 16, borderRadius: 999, background: "var(--sky)", border: "3px solid #fff", boxShadow: "0 0 0 1.5px var(--sky)" }}/>
        {sbb.transfers > 0 && (
          <div style={{ position: "absolute", top: 10, left: "60%", transform: "translateX(-50%)", width: 12, height: 12, borderRadius: 999, background: "#fff", border: "2.5px solid var(--sky)" }}/>
        )}
        <div style={{ position: "absolute", top: 8, right: 0, width: 16, height: 16, borderRadius: 999, background: "var(--forest)", border: "3px solid #fff", boxShadow: "0 0 0 1.5px var(--forest)" }}/>
      </div>
      <div>
        <div style={{ fontSize: 22, fontWeight: 700, color: "var(--stone-900)" }}>{sbb.arrival}</div>
        <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500 }}>Ankunft</div>
      </div>
    </div>
  </div>
);

const RouteMap = ({ d }) => (
  <div style={{
    background: "linear-gradient(180deg, #E9F0E2 0%, #DDE9D4 100%)",
    borderRadius: 14, height: 320, position: "relative", overflow: "hidden",
    border: "1px solid var(--stone-200)",
  }}>
    <svg viewBox="0 0 400 320" style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}>
      <defs>
        <pattern id="grid2" width="20" height="20" patternUnits="userSpaceOnUse">
          <path d="M 20 0 L 0 0 0 20" fill="none" stroke="rgba(58,125,68,0.18)" strokeWidth="0.5"/>
        </pattern>
      </defs>
      <rect width="400" height="320" fill="url(#grid2)"/>
      {/* contour lines */}
      <path d="M0,240 Q120,200 200,220 T400,180" stroke="rgba(58,125,68,0.30)" strokeWidth="1" fill="none"/>
      <path d="M0,160 Q140,130 220,150 T400,110" stroke="rgba(58,125,68,0.25)" strokeWidth="1" fill="none"/>
      <path d="M0,80 Q140,60 240,80 T400,50" stroke="rgba(58,125,68,0.20)" strokeWidth="1" fill="none"/>
      {/* lake */}
      <ellipse cx="80" cy="240" rx="50" ry="14" fill="rgba(74,158,188,0.45)"/>
      {/* route in forest green */}
      <path d="M70,240 Q120,200 160,220 Q220,240 260,180 Q300,140 340,120"
        stroke="var(--forest)" strokeWidth="3.5" strokeLinecap="round" fill="none"
        strokeDasharray="0" />
      {/* start/end markers */}
      <circle cx="70" cy="240" r="8" fill="#fff" stroke="var(--forest)" strokeWidth="3"/>
      <circle cx="340" cy="120" r="8" fill="var(--forest)" stroke="#fff" strokeWidth="3"/>
      {/* km markers */}
      {[[160, 220], [260, 180]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r="4" fill="var(--forest-light)" stroke="var(--forest)" strokeWidth="1.5"/>
      ))}
    </svg>
    <div style={{
      position: "absolute", top: 14, left: 14, padding: "6px 12px",
      background: "rgba(255,255,255,0.95)", borderRadius: 8,
      fontSize: 12, color: "var(--stone-900)", fontWeight: 600, backdropFilter: "blur(6px)",
      display: "inline-flex", alignItems: "center", gap: 6,
    }}>
      <span style={{ width: 6, height: 6, borderRadius: 999, background: "var(--forest)" }}/>
      Veloroute · {d.distance_km} km
    </div>
    <div style={{ position: "absolute", top: 14, right: 14, display: "flex", flexDirection: "column", gap: 6 }}>
      {["+", "−"].map((s, i) => (
        <button key={i} style={{
          width: 32, height: 32, borderRadius: 8, background: "#fff",
          border: "1px solid var(--stone-200)", cursor: "pointer", fontSize: 16, fontWeight: 600,
          color: "var(--stone-900)",
        }}>{s}</button>
      ))}
    </div>
  </div>
);

const StatTile = ({ icon, value, label, accent }) => (
  <div style={{
    background: "#fff", borderRadius: 12, padding: "16px 18px",
    border: "1px solid var(--stone-200)",
    display: "flex", flexDirection: "column", gap: 6,
  }}>
    <div style={{
      width: 34, height: 34, borderRadius: 8,
      background: accent ? `color-mix(in srgb, ${accent} 14%, white)` : "var(--forest-pale)",
      display: "grid", placeItems: "center",
    }}>
      <Icon name={icon} size={18} color={accent || "var(--forest)"} strokeWidth={2}/>
    </div>
    <div style={{ fontSize: 22, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.3, marginTop: 2 }}>{value}</div>
    <div style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.3, textTransform: "uppercase" }}>{label}</div>
  </div>
);

const ElevationProfile = ({ elevation }) => {
  const points = [0, 80, 200, 320, 480, 540, elevation, elevation - 120, elevation - 200, elevation - 350, elevation - 450, 200];
  const max = Math.max(...points);
  const w = 600, h = 100;
  const pts = points.map((p, i) => `${(i / (points.length - 1)) * w},${h - (p / max) * h}`).join(" ");
  const fill = `M0,${h} L${pts.split(" ").join(" L")} L${w},${h} Z`;
  return (
    <div style={{ background: "#fff", border: "1px solid var(--stone-200)", borderRadius: 12, padding: 16 }}>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 8 }}>
        <span style={{ fontSize: 13, fontWeight: 700, color: "var(--stone-900)" }}>Höhenprofil</span>
        <span style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500 }}>↑ {elevation} m · ↓ {elevation - 80} m</span>
      </div>
      <svg viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="none" style={{ width: "100%", height: 100 }}>
        <path d={fill} fill="var(--forest-light)" opacity="0.6"/>
        <polyline points={pts} fill="none" stroke="var(--forest)" strokeWidth="2" strokeLinejoin="round"/>
      </svg>
    </div>
  );
};

const DetailScreen = ({ d, onBack }) => {
  const [scoreOpen, setScoreOpen] = React.useState(false);
  if (!d) return null;
  const c = window.VR_DISCIPLINES[d.discipline].color;
  return (
    <div data-screen-label="03 Detail" style={{ background: "var(--stone)", paddingBottom: 64 }}>
      {/* Hero */}
      <div style={{
        position: "relative", height: 460,
        backgroundImage: `linear-gradient(180deg, rgba(44,44,42,0.10) 0%, rgba(44,44,42,0.55) 100%), url(${d.image})`,
        backgroundSize: "cover", backgroundPosition: "center",
      }}>
        <div style={{ maxWidth: 1280, margin: "0 auto", padding: "24px 32px", position: "relative", height: "100%" }}>
          <button onClick={onBack} style={{
            display: "inline-flex", alignItems: "center", gap: 8,
            padding: "8px 14px", borderRadius: 999,
            background: "rgba(255,255,255,0.92)", border: 0, cursor: "pointer",
            color: "var(--stone-900)", fontSize: 13, fontWeight: 600,
            backdropFilter: "blur(6px)",
          }}>
            <Icon name="arrow-left" size={16}/> Zurück zu Destinationen
          </button>
          <div style={{ position: "absolute", left: 32, right: 32, bottom: 32, color: "#fff" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 10 }}>
              <DisciplinePill discipline={d.discipline} size="md"/>
              <span style={{ fontSize: 12.5, color: "rgba(255,255,255,0.85)", fontWeight: 500 }}>Kanton {d.canton}</span>
            </div>
            <h1 style={{ margin: 0, fontSize: 56, fontWeight: 700, letterSpacing: -1, color: "#fff", textWrap: "balance" }}>{d.name}</h1>
            <p style={{
              margin: "10px 0 0", fontSize: 16, color: "rgba(255,255,255,0.92)",
              fontStyle: "italic", maxWidth: 620, lineHeight: 1.5,
            }}>„{d.reason}"</p>
          </div>
        </div>
      </div>

      <div style={{ maxWidth: 1280, margin: "-60px auto 0", padding: "0 32px", position: "relative" }}>
        <div style={{ display: "grid", gridTemplateColumns: "1.6fr 1fr", gap: 24, alignItems: "start" }}>
          {/* Left column */}
          <div style={{ display: "flex", flexDirection: "column", gap: 20 }}>
            {/* Score + actions card */}
            <div style={{
              background: "#fff", borderRadius: 16, padding: 22,
              border: "1px solid var(--stone-200)", boxShadow: "var(--shadow-card)",
              display: "flex", alignItems: "center", gap: 22,
            }}>
              <div style={{ position: "relative" }}>
                <ScoreBadge value={d.score} breakdown={d.breakdown} size="lg" onInfo={() => setScoreOpen(true)}/>
                {scoreOpen && <ScoreDetailPopover destination={d} onClose={() => setScoreOpen(false)} anchor="left"/>}
              </div>
              <div style={{ flex: 1 }}>
                <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 600, letterSpacing: 0.4, textTransform: "uppercase" }}>VeloRoute Score</div>
                <div style={{ fontSize: 22, fontWeight: 700, color: "var(--stone-900)", marginTop: 2 }}>
                  {scoreLabel(d.score)} für heute
                </div>
                <div style={{ fontSize: 13, color: "var(--stone-600)", marginTop: 2 }}>
                  Gewichtung: Wetter · Routen-Eignung · Reisezeit · Beliebtheit
                </div>
              </div>
              <div style={{ display: "flex", gap: 8 }}>
                <button style={ghostBtn} title="Speichern"><Icon name="heart" size={18}/></button>
                <button style={ghostBtn} title="Teilen"><Icon name="share" size={18}/></button>
              </div>
            </div>

            {/* Stats tiles */}
            <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 12 }}>
              <StatTile icon="ruler" value={`${d.distance_km} km`} label="Distanz"/>
              <StatTile icon="mountain" value={`${d.elevation_m} m`} label="Höhenmeter" accent="var(--sunset)"/>
              <StatTile icon="clock" value={d.duration} label="Fahrtdauer"/>
              <StatTile icon="flame" value={d.difficulty} label="Schwierigkeit" accent={c}/>
            </div>

            {/* Map */}
            <div>
              <SectionTitle title="Veloroute" caption="In Forest Green eingezeichnet"/>
              <RouteMap d={d}/>
            </div>

            {/* Elevation */}
            <ElevationProfile elevation={d.elevation_m}/>
          </div>

          {/* Right column */}
          <div style={{ display: "flex", flexDirection: "column", gap: 20, position: "sticky", top: 84 }}>
            {/* Weather */}
            <div>
              <SectionTitle title="Wetter ab Ankunft" caption={`Heute · ab ${d.sbb.arrival}`}/>
              <HourlyForecast baseTemp={d.weather.temp} baseRain={d.weather.rain} baseIcon={d.weather.icon}/>
              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 8, marginTop: 10 }}>
                <MiniMetric icon="thermometer" value={`${d.weather.temp}°`} label="Schnitt"/>
                <MiniMetric icon="droplet" value={`${d.weather.rain}%`} label="Regen"/>
                <MiniMetric icon="wind" value="12 km/h" label="Wind"/>
              </div>
            </div>

            {/* SBB */}
            <div>
              <SectionTitle title="Anreise mit SBB" caption="ÖV-Verbindung"/>
              <SbbTimeline sbb={d.sbb}/>
            </div>

            {/* CTAs */}
            <div style={{ display: "flex", flexDirection: "column", gap: 10 }}>
              <button style={primaryBtn}>
                Jetzt planen
                <Icon name="arrow-right" size={18} color="#fff" strokeWidth={2.2}/>
              </button>
              <button style={ghostCtaBtn}>
                <Icon name="download" size={16}/> Route exportieren (GPX)
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

const SectionTitle = ({ title, caption }) => (
  <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", marginBottom: 10 }}>
    <h2 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.2 }}>{title}</h2>
    {caption && <span style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500 }}>{caption}</span>}
  </div>
);

const MiniMetric = ({ icon, value, label }) => (
  <div style={{
    background: "#fff", borderRadius: 10, padding: "10px 12px",
    border: "1px solid var(--stone-200)",
    display: "flex", flexDirection: "column", gap: 2,
  }}>
    <span style={{ display: "inline-flex", alignItems: "center", gap: 6, color: "var(--stone-900)", fontWeight: 700, fontSize: 14 }}>
      <Icon name={icon} size={14} color="var(--sky)" strokeWidth={2}/> {value}
    </span>
    <span style={{ fontSize: 10.5, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.3, textTransform: "uppercase" }}>{label}</span>
  </div>
);

const ghostBtn = {
  width: 40, height: 40, borderRadius: 10,
  border: "1px solid var(--stone-200)", background: "#fff", cursor: "pointer",
  color: "var(--stone-600)", display: "grid", placeItems: "center",
};
const primaryBtn = {
  padding: "16px 22px", borderRadius: 10, border: 0, cursor: "pointer",
  background: "var(--forest)", color: "#fff", fontSize: 15, fontWeight: 600,
  display: "flex", alignItems: "center", justifyContent: "center", gap: 8,
  boxShadow: "0 6px 18px rgba(58,125,68,0.30)",
};
const ghostCtaBtn = {
  padding: "13px 22px", borderRadius: 10, cursor: "pointer",
  background: "transparent", color: "var(--forest-dark)", fontSize: 14, fontWeight: 600,
  border: "1.5px solid var(--forest-light)",
  display: "flex", alignItems: "center", justifyContent: "center", gap: 8,
};

window.DetailScreen = DetailScreen;
