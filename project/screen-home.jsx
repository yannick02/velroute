// VeloRoute — Home / Discover screen (desktop)
// Two hero variants: "overlay" (image with text on top) and "split" (split card)

const HERO_IMG = "https://images.unsplash.com/photo-1502786129293-79981df4e689?w=2000&q=80";

const LevelChips = ({ value, onChange }) => {
  const items = [
    { id: "anfaenger", label: "Anfänger", sub: "≤ 30 km" },
    { id: "mittel", label: "Mittel", sub: "30–60 km" },
    { id: "profi", label: "Profi", sub: "60+ km" },
  ];
  return (
    <div style={{ display: "flex", gap: 10 }}>
      {items.map((it) => {
        const active = value === it.id;
        return (
          <button key={it.id} onClick={() => onChange(it.id)} style={{
            flex: 1, padding: "12px 14px", borderRadius: 12,
            border: active ? "2px solid var(--forest)" : "1.5px solid var(--stone-200)",
            background: active ? "var(--forest-pale)" : "#fff",
            cursor: "pointer", textAlign: "left",
            display: "flex", flexDirection: "column", gap: 2,
          }}>
            <span style={{ fontSize: 14, fontWeight: 600, color: active ? "var(--forest-dark)" : "var(--stone-900)" }}>{it.label}</span>
            <span style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 500 }}>{it.sub}</span>
          </button>
        );
      })}
    </div>
  );
};

const DisciplineSelector = ({ value, onChange, dense = false }) => {
  const items = [
    { id: "road",   label: "Rennrad",      desc: "Asphalt, lange Etappen" },
    { id: "gravel", label: "Gravel",       desc: "Schotter & Naturwege" },
    { id: "mtb",    label: "Mountainbike", desc: "Trails & Höhenmeter" },
  ];
  if (dense) {
    return (
      <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 8 }}>
        {items.map((it) => {
          const active = value === it.id;
          const c = window.VR_DISCIPLINES[it.id].color;
          return (
            <button key={it.id} onClick={() => onChange(it.id)} style={{
              padding: "10px 8px", borderRadius: 10,
              border: active ? `2px solid ${c}` : "1.5px solid var(--stone-200)",
              background: active ? `color-mix(in srgb, ${c} 8%, white)` : "#fff",
              cursor: "pointer", textAlign: "center",
              display: "flex", flexDirection: "column", alignItems: "center", gap: 6,
              minWidth: 0,
            }}>
              <div style={{
                width: 28, height: 28, borderRadius: 8,
                background: active ? c : `color-mix(in srgb, ${c} 14%, white)`,
                display: "grid", placeItems: "center", flexShrink: 0,
              }}>
                <Icon name={window.VR_DISCIPLINES[it.id].icon} size={16} color={active ? "#fff" : c} strokeWidth={1.8}/>
              </div>
              <span style={{
                fontSize: 11.5, fontWeight: 600, lineHeight: 1.2,
                color: active ? "var(--stone-900)" : "var(--stone-600)",
                textAlign: "center", maxWidth: "100%",
              }}>{it.label}</span>
            </button>
          );
        })}
      </div>
    );
  }
  return (
    <div style={{ display: "grid", gridTemplateColumns: "repeat(3, 1fr)", gap: 10 }}>
      {items.map((it) => {
        const active = value === it.id;
        const c = window.VR_DISCIPLINES[it.id].color;
        return (
          <button key={it.id} onClick={() => onChange(it.id)} style={{
            padding: "14px 14px", borderRadius: 12,
            border: active ? `2px solid ${c}` : "1.5px solid var(--stone-200)",
            background: active ? `color-mix(in srgb, ${c} 8%, white)` : "#fff",
            cursor: "pointer", textAlign: "left",
            display: "flex", alignItems: "center", gap: 12, minWidth: 0,
          }}>
            <div style={{
              width: 36, height: 36, borderRadius: 10,
              background: active ? c : `color-mix(in srgb, ${c} 14%, white)`,
              display: "grid", placeItems: "center", flexShrink: 0,
            }}>
              <Icon name={window.VR_DISCIPLINES[it.id].icon} size={20} color={active ? "#fff" : c} strokeWidth={1.8}/>
            </div>
            <div style={{ display: "flex", flexDirection: "column", gap: 2, minWidth: 0 }}>
              <span style={{ fontSize: 14, fontWeight: 600, color: "var(--stone-900)", whiteSpace: "nowrap" }}>{it.label}</span>
              <span style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 500, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{it.desc}</span>
            </div>
          </button>
        );
      })}
    </div>
  );
};

const PlanForm = ({ form, setForm, onSubmit, dense = false }) => (
  <div style={{ display: "flex", flexDirection: "column", gap: dense ? 14 : 18 }}>
    {/* Standort */}
    <div>
      <label style={labelStyle}>Standort</label>
      <div style={inputWrap}>
        <Icon name="navigation" size={18} color="var(--forest)" strokeWidth={2}/>
        <input value={form.location} onChange={(e) => setForm({ ...form, location: e.target.value })}
          placeholder="Dein aktueller Standort" style={inputStyle} />
        <button style={chipBtn}>GPS</button>
      </div>
    </div>
    {/* Datum + Zeit */}
    <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10 }}>
      <div>
        <label style={labelStyle}>Datum</label>
        <div style={inputWrap}>
          <Icon name="calendar" size={16} color="var(--stone-600)" strokeWidth={2}/>
          <input value={form.date} onChange={(e) => setForm({ ...form, date: e.target.value })} style={inputStyle} />
        </div>
      </div>
      <div>
        <label style={labelStyle}>Abfahrt</label>
        <div style={inputWrap}>
          <Icon name="clock" size={16} color="var(--stone-600)" strokeWidth={2}/>
          <input value={form.time} onChange={(e) => setForm({ ...form, time: e.target.value })} style={inputStyle} />
        </div>
      </div>
    </div>
    {/* Max. Reisezeit */}
    <div>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 8, gap: 12 }}>
        <label style={{ ...labelStyle, marginBottom: 0, whiteSpace: "nowrap" }}>Max. Reisezeit</label>
        <span style={{ fontSize: 14, fontWeight: 700, color: "var(--forest-dark)" }}>
          {(() => {
            const m = Number(form.maxTravel);
            if (m < 60) return `${m} min`;
            const h = Math.floor(m / 60), r = m % 60;
            return r === 0 ? `${h} h` : `${h} h ${r} min`;
          })()}
        </span>
      </div>
      <div style={{ position: "relative", padding: "4px 0 0" }}>
        <input
          type="range" min={30} max={300} step={15}
          value={form.maxTravel}
          onChange={(e) => setForm({ ...form, maxTravel: e.target.value })}
          style={{ width: "100%", accentColor: "var(--forest)" }}
        />
        <div style={{
          display: "flex", justifyContent: "space-between",
          fontSize: 11, color: "var(--stone-600)", fontWeight: 500, marginTop: 2,
        }}>
          <span>30 min</span>
          <span>2 h</span>
          <span>5 h</span>
        </div>
      </div>
    </div>
    {/* Disziplin */}
    <div>
      <label style={labelStyle}>Disziplin</label>
      <DisciplineSelector value={form.discipline} onChange={(d) => setForm({ ...form, discipline: d })} dense={dense} />
    </div>
    {/* Level */}
    <div>
      <label style={labelStyle}>Erfahrungslevel</label>
      <LevelChips value={form.level} onChange={(l) => setForm({ ...form, level: l })} />
    </div>
    {/* CTA */}
    <button onClick={onSubmit} style={{
      marginTop: 4, padding: "16px 20px", borderRadius: "var(--r-button)",
      background: "var(--forest)", color: "#fff", border: 0, cursor: "pointer",
      fontSize: 15, fontWeight: 600, letterSpacing: 0.1,
      display: "flex", alignItems: "center", justifyContent: "center", gap: 8,
      boxShadow: "0 4px 14px rgba(58,125,68,0.30)",
    }}>
      Destinationen finden
      <Icon name="arrow-right" size={18} color="#fff" strokeWidth={2.2}/>
    </button>
  </div>
);

const labelStyle = {
  display: "block", fontSize: 12, fontWeight: 600, color: "var(--stone-600)",
  marginBottom: 6, letterSpacing: 0.3, textTransform: "uppercase",
};
const inputWrap = {
  display: "flex", alignItems: "center", gap: 10,
  background: "#fff", border: "1.5px solid var(--stone-200)",
  borderRadius: "var(--r-input)", padding: "12px 14px",
};
const inputStyle = {
  flex: 1, border: 0, outline: 0, fontSize: 14, fontWeight: 500,
  color: "var(--stone-900)", fontFamily: "var(--font)", background: "transparent",
};
const chipBtn = {
  padding: "4px 10px", borderRadius: 999, border: "1px solid var(--forest-light)",
  background: "var(--forest-pale)", color: "var(--forest-dark)", fontSize: 11, fontWeight: 600,
  cursor: "pointer",
};

// ── Hero variant A: full-bleed image with overlay form ─────────
const HeroOverlay = ({ form, setForm, onSubmit }) => (
  <section style={{ position: "relative", minHeight: 620, overflow: "hidden" }}>
    <div style={{
      position: "absolute", inset: 0,
      backgroundImage: `linear-gradient(180deg, rgba(46,99,55,0.55) 0%, rgba(46,99,55,0.25) 40%, rgba(247,245,240,0.0) 100%), url(${HERO_IMG})`,
      backgroundSize: "cover", backgroundPosition: "center",
    }} />
    <div style={{
      position: "relative", maxWidth: 1280, margin: "0 auto",
      padding: "60px 32px 80px",
      display: "grid", gridTemplateColumns: "1.1fr 460px", gap: 60, alignItems: "start",
    }}>
      <div style={{ color: "#fff", paddingTop: 20 }}>
        <div style={{
          display: "inline-flex", alignItems: "center", gap: 8,
          padding: "6px 12px", borderRadius: 999,
          background: "rgba(255,255,255,0.18)", backdropFilter: "blur(8px)",
          fontSize: 12, fontWeight: 600, letterSpacing: 0.4,
          marginBottom: 28, border: "1px solid rgba(255,255,255,0.3)",
        }}>
          <span style={{ width: 6, height: 6, borderRadius: 999, background: "#fff" }}/>
          DEINE NÄCHSTE TOUR · SCHWEIZ
        </div>
        <h1 style={{
          margin: 0, fontSize: 52, fontWeight: 700, lineHeight: 1.05, letterSpacing: -1,
          color: "#fff", textWrap: "balance",
        }}>
          Deine Velotour.<br/>
          <span style={{ fontStyle: "italic", fontWeight: 500 }}>Perfekt geplant.</span>
        </h1>
        <p style={{ marginTop: 20, fontSize: 17, lineHeight: 1.55, color: "rgba(255,255,255,0.90)", maxWidth: 480, fontWeight: 400 }}>
          Wir kombinieren ÖV-Verbindung, Wetterprognose zur Ankunft und passende Routen
          zu einem persönlichen Score — für jede Disziplin.
        </p>
        <div style={{ display: "flex", gap: 10, marginTop: 28 }}>
          {["Rennrad", "Gravel", "MTB"].map((l, i) => (
            <span key={l} style={{
              padding: "6px 14px", borderRadius: 999,
              background: "rgba(255,255,255,0.14)", color: "#fff",
              fontSize: 13, fontWeight: 600, border: "1px solid rgba(255,255,255,0.28)",
            }}>{l}</span>
          ))}
        </div>
        <div style={{ display: "flex", gap: 32, marginTop: 56, color: "rgba(255,255,255,0.92)" }}>
          {[
            { n: "248", l: "Routen kuratiert" },
            { n: "26", l: "Kantone abgedeckt" },
            { n: "5 min", l: "SBB-Cache" },
          ].map((s) => (
            <div key={s.l}>
              <div style={{ fontSize: 32, fontWeight: 700, letterSpacing: -0.5 }}>{s.n}</div>
              <div style={{ fontSize: 12, color: "rgba(255,255,255,0.75)", fontWeight: 500, letterSpacing: 0.3, textTransform: "uppercase" }}>{s.l}</div>
            </div>
          ))}
        </div>
      </div>
      <div style={{
        background: "#fff", borderRadius: 16, padding: 28,
        boxShadow: "0 24px 60px rgba(44,44,42,0.25)",
        border: "1px solid rgba(255,255,255,0.6)",
      }}>
        <div style={{ marginBottom: 20 }}>
          <div style={{ fontSize: 11.5, color: "var(--forest)", fontWeight: 600, letterSpacing: 0.5, textTransform: "uppercase" }}>Tourenplaner</div>
          <h2 style={{ margin: "4px 0 0", fontSize: 22, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.3 }}>Wohin heute?</h2>
        </div>
        <PlanForm form={form} setForm={setForm} onSubmit={onSubmit} dense />
      </div>
    </div>
  </section>
);

// ── Hero variant B: split layout, image right, form left on stone ─
const HeroSplit = ({ form, setForm, onSubmit }) => (
  <section style={{ background: "var(--stone)", padding: "48px 32px 64px" }}>
    <div style={{
      maxWidth: 1280, margin: "0 auto",
      display: "grid", gridTemplateColumns: "1fr 1fr", gap: 32, minHeight: 580,
    }}>
      <div style={{
        background: "#fff", borderRadius: 18, padding: "44px 44px 36px",
        border: "1px solid var(--stone-200)", boxShadow: "var(--shadow-card)",
        display: "flex", flexDirection: "column", justifyContent: "space-between",
      }}>
        <div>
          <div style={{
            display: "inline-flex", alignItems: "center", gap: 8,
            padding: "5px 12px", borderRadius: 999, background: "var(--forest-pale)",
            color: "var(--forest-dark)", fontSize: 11.5, fontWeight: 600, letterSpacing: 0.4,
            border: "1px solid var(--forest-light)",
          }}>
            <span style={{ width: 6, height: 6, borderRadius: 999, background: "var(--forest)" }}/>
            HEUTE · 12. APRIL · BERN
          </div>
          <h1 style={{
            margin: "20px 0 0", fontSize: 52, fontWeight: 700, lineHeight: 1.05, letterSpacing: -1,
            color: "var(--stone-900)", textWrap: "balance",
          }}>
            Deine Velotour.<br/>
            <span style={{ color: "var(--forest)", fontStyle: "italic", fontWeight: 600 }}>Perfekt geplant.</span>
          </h1>
          <p style={{ marginTop: 16, fontSize: 16, lineHeight: 1.55, color: "var(--stone-600)", maxWidth: 440 }}>
            ÖV, Wetter und Route — kombiniert zu einem Score, der zu dir und deinem Tag passt.
          </p>
        </div>
        <div style={{ marginTop: 28 }}>
          <PlanForm form={form} setForm={setForm} onSubmit={onSubmit} dense />
        </div>
      </div>
      <div style={{
        position: "relative", borderRadius: 18, overflow: "hidden",
        backgroundImage: `url(${HERO_IMG})`, backgroundSize: "cover", backgroundPosition: "center",
        minHeight: 580,
      }}>
        <div style={{
          position: "absolute", inset: 0,
          background: "linear-gradient(180deg, rgba(46,99,55,0.10) 0%, rgba(46,99,55,0.55) 100%)",
        }}/>
        <div style={{ position: "absolute", left: 28, right: 28, bottom: 28, color: "#fff" }}>
          <div style={{ fontSize: 11.5, fontWeight: 600, letterSpacing: 0.5, textTransform: "uppercase", opacity: 0.85 }}>Heute aktiv</div>
          <div style={{ marginTop: 6, fontSize: 24, fontWeight: 700, letterSpacing: -0.3 }}>Lavaux · Genfersee</div>
          <div style={{ marginTop: 14, display: "flex", gap: 10, flexWrap: "wrap" }}>
            <span style={overlayChip}><Icon name="sun" size={13} color="#fff"/> 22°</span>
            <span style={overlayChip}><Icon name="train" size={13} color="#fff"/> 48 min</span>
            <span style={overlayChip}><Icon name="bike" size={13} color="#fff"/> 38 km · Rennrad</span>
            <span style={{ ...overlayChip, background: "rgba(255,255,255,0.95)", color: "var(--forest-dark)" }}>Score 92</span>
          </div>
        </div>
      </div>
    </div>
  </section>
);

const overlayChip = {
  display: "inline-flex", alignItems: "center", gap: 6,
  padding: "6px 12px", borderRadius: 999,
  background: "rgba(255,255,255,0.18)", color: "#fff",
  fontSize: 12.5, fontWeight: 600,
  border: "1px solid rgba(255,255,255,0.28)", backdropFilter: "blur(6px)",
};

// ── Discover trending strip below hero ──────────────────────────
const TrendingStrip = ({ destinations, onPick }) => (
  <section style={{ maxWidth: 1280, margin: "0 auto", padding: "48px 32px 64px" }}>
    <div style={{ display: "flex", alignItems: "baseline", justifyContent: "space-between", marginBottom: 22 }}>
      <div>
        <div style={{ fontSize: 12, color: "var(--forest)", fontWeight: 600, letterSpacing: 0.5, textTransform: "uppercase" }}>Diese Woche beliebt</div>
        <h2 style={{ margin: "4px 0 0", fontSize: 26, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.4 }}>
          Trending Destinationen
        </h2>
      </div>
      <button style={{
        background: "transparent", border: 0, cursor: "pointer",
        color: "var(--forest-dark)", fontSize: 13, fontWeight: 600,
        display: "inline-flex", alignItems: "center", gap: 4,
      }}>Alle ansehen <Icon name="arrow-right" size={14} color="var(--forest-dark)"/></button>
    </div>
    <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 16 }}>
      {destinations.slice(0, 4).map((d) => (
        <button key={d.id} onClick={() => onPick(d)} style={{
          textAlign: "left", padding: 0, border: "1px solid var(--stone-200)", borderRadius: 14,
          overflow: "hidden", background: "#fff", cursor: "pointer",
          boxShadow: "var(--shadow-card)",
        }}>
          <div style={{
            height: 140, backgroundImage: `url(${d.image})`,
            backgroundSize: "cover", backgroundPosition: "center", position: "relative",
          }}>
            <div style={{ position: "absolute", top: 10, left: 10 }}>
              <DisciplinePill discipline={d.discipline} />
            </div>
            <div style={{
              position: "absolute", bottom: 10, right: 10,
              width: 38, height: 38, borderRadius: 999,
              background: "#fff", border: `2px solid ${scoreColor(d.score)}`,
              color: scoreColor(d.score), fontWeight: 700, fontSize: 14,
              display: "grid", placeItems: "center",
            }}>{d.score}</div>
          </div>
          <div style={{ padding: 14 }}>
            <div style={{ fontSize: 15, fontWeight: 700, color: "var(--stone-900)" }}>{d.name}</div>
            <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500, marginTop: 2 }}>
              {d.canton} · {d.distance_km} km · {d.duration}
            </div>
          </div>
        </button>
      ))}
    </div>
  </section>
);

const HomeScreen = ({ form, setForm, onSubmit, heroVariant, destinations, onPick }) => (
  <div data-screen-label="01 Home / Discover">
    {heroVariant === "split" ? (
      <HeroSplit form={form} setForm={setForm} onSubmit={onSubmit}/>
    ) : (
      <HeroOverlay form={form} setForm={setForm} onSubmit={onSubmit}/>
    )}
    <TrendingStrip destinations={destinations} onPick={onPick}/>
  </div>
);

window.HomeScreen = HomeScreen;
