// VeloRoute — Saved / Gespeichert screen
// Lists user's saved destinations with downloadable GPX route variants

const ROUTE_VARIANTS = {
  lavaux: [
    { id: "l-classic", name: "Lavaux Klassiker", km: 38, hm: 520, level: "Mittel", duration: "2h 40", file: "lavaux-klassiker.gpx", size: "84 KB", date: "12. Apr 2025" },
    { id: "l-vineyards", name: "Weinberge-Schleife", km: 24, hm: 320, level: "Einfach", duration: "1h 30", file: "lavaux-weinberge.gpx", size: "52 KB", date: "12. Apr 2025" },
    { id: "l-grand", name: "Grand Tour Genfersee", km: 62, hm: 780, level: "Anspruchsvoll", duration: "4h 10", file: "lavaux-grand-tour.gpx", size: "138 KB", date: "12. Apr 2025" },
  ],
  emmental: [
    { id: "e-hills", name: "Hügel & Käser", km: 52, hm: 780, level: "Mittel", duration: "3h 20", file: "emmental-huegel.gpx", size: "112 KB", date: "10. Apr 2025" },
    { id: "e-short", name: "Kurze Runde Burgdorf", km: 28, hm: 380, level: "Einfach", duration: "1h 40", file: "emmental-burgdorf.gpx", size: "62 KB", date: "10. Apr 2025" },
  ],
  lenzerheide: [
    { id: "len-flow", name: "Rothorn Flow Trail", km: 14, hm: 480, level: "Mittel", duration: "1h 20", file: "lenzerheide-rothorn.gpx", size: "44 KB", date: "08. Apr 2025" },
    { id: "len-enduro", name: "Enduro-Tour Parpaner", km: 24, hm: 1240, level: "Anspruchsvoll", duration: "3h 05", file: "lenzerheide-parpaner.gpx", size: "98 KB", date: "08. Apr 2025" },
  ],
  aare: [
    { id: "a-flat", name: "Aare entlang", km: 42, hm: 280, level: "Einfach", duration: "2h 30", file: "aaretal-flach.gpx", size: "92 KB", date: "05. Apr 2025" },
  ],
};

const formatGpxPreview = (route, dest) => `<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="VeloRoute"
  xmlns="http://www.topografix.com/GPX/1/1">
  <metadata>
    <name>${route.name}</name>
    <desc>${dest.name} · ${dest.canton} · ${route.duration}</desc>
    <time>2025-04-12T09:00:00Z</time>
  </metadata>
  <trk>
    <name>${route.name}</name>
    <trkseg>
      <trkpt lat="46.5197" lon="6.6323"><ele>372</ele></trkpt>
      <trkpt lat="46.5208" lon="6.6391"><ele>380</ele></trkpt>
      ...
    </trkseg>
  </trk>
</gpx>`;

// Build a tiny SVG route silhouette per variant (decorative)
const RouteSilhouette = ({ seed = 0, color = "var(--forest)" }) => {
  const paths = [
    "M4 24 Q14 8 30 18 T58 14 T76 22",
    "M4 18 Q18 28 34 16 T58 24 T76 12",
    "M4 22 Q12 14 26 22 T46 12 T66 24 T76 18",
    "M4 16 Q20 24 36 14 T62 22 T76 14",
  ];
  return (
    <svg width="80" height="32" viewBox="0 0 80 32" fill="none">
      <path d={paths[seed % paths.length]} stroke={color} strokeWidth="2.2" strokeLinecap="round" fill="none"/>
      <circle cx="4" cy={[24,18,22,16][seed%4]} r="2" fill="#fff" stroke={color} strokeWidth="1.6"/>
      <circle cx="76" cy={[22,12,18,14][seed%4]} r="2" fill={color}/>
    </svg>
  );
};

const downloadGpx = (route, dest) => {
  const gpx = formatGpxPreview(route, dest);
  const blob = new Blob([gpx], { type: "application/gpx+xml" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = route.file;
  document.body.appendChild(a); a.click();
  document.body.removeChild(a);
  setTimeout(() => URL.revokeObjectURL(url), 1000);
};

const RouteRow = ({ route, dest, idx, onPreview }) => {
  const [downloaded, setDownloaded] = React.useState(false);
  const c = window.VR_DISCIPLINES[dest.discipline].color;
  return (
    <div style={{
      display: "grid",
      gridTemplateColumns: "auto 1.6fr 1fr 1fr 1fr auto",
      gap: 18, alignItems: "center",
      padding: "16px 20px",
      borderTop: idx === 0 ? 0 : "1px solid var(--stone-200)",
    }}>
      <RouteSilhouette seed={idx} color={c}/>
      <div>
        <div style={{ fontSize: 14.5, fontWeight: 600, color: "var(--stone-900)" }}>{route.name}</div>
        <div style={{ fontSize: 12, color: "var(--stone-600)", fontWeight: 500, marginTop: 2 }}>
          {route.file} · {route.size} · gespeichert {route.date}
        </div>
      </div>
      <Metric icon="ruler" value={`${route.km} km`}/>
      <Metric icon="mountain" value={`${route.hm} m`}/>
      <Metric icon="flame" value={route.level} accent={c}/>
      <div style={{ display: "flex", gap: 6 }}>
        <button onClick={() => onPreview(route, dest)} style={iconBtn} title="Vorschau">
          <Icon name="info" size={16}/>
        </button>
        <button onClick={() => { downloadGpx(route, dest); setDownloaded(true); setTimeout(() => setDownloaded(false), 1800); }}
          style={{
            ...primaryDownloadBtn,
            background: downloaded ? "var(--forest-dark)" : "var(--forest)",
          }}>
          <Icon name="download" size={15} color="#fff" strokeWidth={2.2}/>
          {downloaded ? "Geladen" : "GPX"}
        </button>
      </div>
    </div>
  );
};

const Metric = ({ icon, value, accent }) => (
  <span style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 13, fontWeight: 600, color: "var(--stone-900)" }}>
    <Icon name={icon} size={14} color={accent || "var(--stone-600)"}/>
    {value}
  </span>
);

const SavedDestinationGroup = ({ dest, routes, onPreview, onOpen }) => {
  const c = window.VR_DISCIPLINES[dest.discipline].color;
  return (
    <section style={{
      background: "#fff", borderRadius: 16, border: "1px solid var(--stone-200)",
      boxShadow: "var(--shadow-card)", overflow: "hidden", marginBottom: 16,
    }}>
      <header style={{
        display: "flex", alignItems: "center", gap: 16, padding: "16px 20px",
        background: "var(--stone)", borderBottom: "1px solid var(--stone-200)",
      }}>
        <div style={{
          width: 56, height: 56, borderRadius: 10,
          backgroundImage: `url(${dest.image})`,
          backgroundSize: "cover", backgroundPosition: "center",
          flexShrink: 0,
        }}/>
        <div style={{ flex: 1, minWidth: 0 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 4 }}>
            <h3 style={{ margin: 0, fontSize: 18, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.2 }}>{dest.name}</h3>
            <DisciplinePill discipline={dest.discipline}/>
          </div>
          <div style={{ fontSize: 12.5, color: "var(--stone-600)", fontWeight: 500 }}>
            Kanton {dest.canton} · {routes.length} Route{routes.length > 1 ? "n" : ""} · zuletzt gespeichert {routes[0].date}
          </div>
        </div>
        <button onClick={() => downloadAll(routes, dest)} style={ghostDownloadBtn}>
          <Icon name="download" size={15}/> Alle als ZIP
        </button>
        <button onClick={() => onOpen(dest)} style={ghostOpenBtn} title="Destination öffnen">
          <Icon name="chevron-right" size={16}/>
        </button>
      </header>
      <div>
        {routes.map((r, i) => (
          <RouteRow key={r.id} route={r} dest={dest} idx={i} onPreview={onPreview}/>
        ))}
      </div>
    </section>
  );
};

const downloadAll = (routes, dest) => {
  // No real ZIP — sequential downloads as a friendly stand-in
  routes.forEach((r, i) => setTimeout(() => downloadGpx(r, dest), i * 250));
};

const PreviewModal = ({ payload, onClose }) => {
  if (!payload) return null;
  const { route, dest } = payload;
  return (
    <div onClick={onClose} style={{
      position: "fixed", inset: 0, background: "rgba(44,44,42,0.45)",
      display: "grid", placeItems: "center", zIndex: 100, backdropFilter: "blur(4px)",
    }}>
      <div onClick={(e) => e.stopPropagation()} style={{
        width: 560, maxWidth: "92vw", background: "#fff", borderRadius: 16,
        boxShadow: "var(--shadow-pop)", overflow: "hidden",
      }}>
        <div style={{ padding: "18px 22px", borderBottom: "1px solid var(--stone-200)", display: "flex", alignItems: "center", justifyContent: "space-between" }}>
          <div>
            <div style={{ fontSize: 11.5, color: "var(--stone-600)", fontWeight: 600, letterSpacing: 0.4, textTransform: "uppercase" }}>GPX-Vorschau</div>
            <div style={{ fontSize: 17, fontWeight: 700, color: "var(--stone-900)", marginTop: 2 }}>{route.name} · {dest.name}</div>
          </div>
          <button onClick={onClose} style={iconBtn}><Icon name="close" size={16}/></button>
        </div>
        <pre style={{
          margin: 0, padding: 18, background: "var(--stone)",
          fontSize: 12, fontFamily: "ui-monospace, SF Mono, Menlo, monospace",
          color: "var(--stone-900)", lineHeight: 1.6, overflow: "auto", maxHeight: 360,
        }}>{formatGpxPreview(route, dest)}</pre>
        <div style={{ padding: 16, display: "flex", justifyContent: "flex-end", gap: 8, borderTop: "1px solid var(--stone-200)" }}>
          <button onClick={onClose} style={ghostOpenBtn}>Schliessen</button>
          <button onClick={() => downloadGpx(route, dest)} style={primaryDownloadBtn}>
            <Icon name="download" size={15} color="#fff" strokeWidth={2.2}/> Herunterladen
          </button>
        </div>
      </div>
    </div>
  );
};

const SavedScreen = ({ destinations, onOpen }) => {
  const [preview, setPreview] = React.useState(null);
  const savedIds = ["lavaux", "emmental", "lenzerheide", "aare"];
  const groups = savedIds
    .map((id) => ({ dest: destinations.find((d) => d.id === id), routes: ROUTE_VARIANTS[id] || [] }))
    .filter((g) => g.dest && g.routes.length);

  const totalRoutes = groups.reduce((s, g) => s + g.routes.length, 0);
  const totalKm = groups.reduce((s, g) => s + g.routes.reduce((a, r) => a + r.km, 0), 0);
  const totalHm = groups.reduce((s, g) => s + g.routes.reduce((a, r) => a + r.hm, 0), 0);

  return (
    <div data-screen-label="04 Gespeichert" style={{ background: "var(--stone)", minHeight: "calc(100vh - 64px)", padding: "32px 32px 64px" }}>
      <div style={{ maxWidth: 1100, margin: "0 auto" }}>
        {/* Header */}
        <div style={{ display: "flex", alignItems: "flex-end", justifyContent: "space-between", marginBottom: 22, gap: 24, flexWrap: "wrap" }}>
          <div>
            <div style={{ fontSize: 12, color: "var(--forest)", fontWeight: 600, letterSpacing: 0.5, textTransform: "uppercase" }}>Bibliothek</div>
            <h1 style={{ margin: "4px 0 0", fontSize: 32, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.5 }}>Gespeicherte Routen</h1>
            <p style={{ margin: "8px 0 0", fontSize: 14, color: "var(--stone-600)", maxWidth: 540, lineHeight: 1.5 }}>
              Lade deine geeigneten Routen als <strong style={{ color: "var(--stone-900)" }}>GPX-Datei</strong> herunter
              und übertrage sie auf dein Garmin, Wahoo oder die SchweizMobil-App.
            </p>
          </div>
          <div style={{ display: "flex", gap: 24 }}>
            <Stat label="Destinationen" value={groups.length}/>
            <Stat label="Routen" value={totalRoutes}/>
            <Stat label="Total km" value={totalKm}/>
            <Stat label="Total Hm" value={`${totalHm.toLocaleString("de-CH")} m`}/>
          </div>
        </div>

        {/* Tabs / quick filters */}
        <div style={{
          display: "flex", alignItems: "center", justifyContent: "space-between",
          padding: "14px 20px", background: "#fff",
          borderRadius: 12, border: "1px solid var(--stone-200)", marginBottom: 20,
        }}>
          <div style={{ display: "flex", gap: 6 }}>
            {[
              { id: "all", label: "Alle", count: totalRoutes },
              { id: "road", label: "Rennrad" },
              { id: "gravel", label: "Gravel" },
              { id: "mtb", label: "MTB" },
            ].map((t, i) => (
              <button key={t.id} style={{
                padding: "7px 14px", borderRadius: 8, border: 0, cursor: "pointer",
                background: i === 0 ? "var(--forest-pale)" : "transparent",
                color: i === 0 ? "var(--forest-dark)" : "var(--stone-600)",
                fontSize: 13, fontWeight: 600,
              }}>{t.label}{t.count ? ` · ${t.count}` : ""}</button>
            ))}
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
            <span style={{ fontSize: 12.5, color: "var(--stone-600)", fontWeight: 500 }}>GPX-Format</span>
            <button onClick={() => groups.forEach((g) => downloadAll(g.routes, g.dest))} style={primaryDownloadBtn}>
              <Icon name="download" size={15} color="#fff" strokeWidth={2.2}/>
              Alle herunterladen
            </button>
          </div>
        </div>

        {/* Groups */}
        {groups.map((g) => (
          <SavedDestinationGroup key={g.dest.id} dest={g.dest} routes={g.routes}
            onPreview={(route, dest) => setPreview({ route, dest })} onOpen={onOpen}/>
        ))}

        {/* Empty hint card */}
        <div style={{
          marginTop: 8, padding: "20px 24px",
          background: "var(--forest-pale)", border: "1px dashed var(--forest-light)",
          borderRadius: 14, display: "flex", alignItems: "center", gap: 16,
        }}>
          <div style={{
            width: 44, height: 44, borderRadius: 12, background: "#fff",
            border: "1px solid var(--forest-light)", display: "grid", placeItems: "center",
          }}><Icon name="heart" size={20} color="var(--forest)" strokeWidth={2}/></div>
          <div style={{ flex: 1 }}>
            <div style={{ fontSize: 14, fontWeight: 700, color: "var(--stone-900)" }}>Mehr Routen entdecken?</div>
            <div style={{ fontSize: 13, color: "var(--stone-600)", marginTop: 2 }}>Speichere weitere Touren mit dem Herz-Icon auf der Detailseite — sie erscheinen hier.</div>
          </div>
          <button style={primaryDownloadBtn} onClick={() => onOpen(destinations[0])}>
            <Icon name="search" size={15} color="#fff" strokeWidth={2.2}/> Destinationen entdecken
          </button>
        </div>
      </div>

      <PreviewModal payload={preview} onClose={() => setPreview(null)}/>
    </div>
  );
};

const Stat = ({ label, value }) => (
  <div style={{
    background: "#fff", borderRadius: 10, padding: "10px 16px",
    border: "1px solid var(--stone-200)", minWidth: 92,
  }}>
    <div style={{ fontSize: 22, fontWeight: 700, color: "var(--stone-900)", letterSpacing: -0.3, lineHeight: 1.1 }}>{value}</div>
    <div style={{ fontSize: 11, color: "var(--stone-600)", fontWeight: 500, letterSpacing: 0.3, textTransform: "uppercase", marginTop: 2 }}>{label}</div>
  </div>
);

const iconBtn = {
  width: 32, height: 32, borderRadius: 8,
  background: "#fff", border: "1px solid var(--stone-200)", cursor: "pointer",
  color: "var(--stone-600)", display: "grid", placeItems: "center",
};
const ghostOpenBtn = {
  padding: "8px 14px", borderRadius: 8, cursor: "pointer",
  border: "1px solid var(--stone-200)", background: "#fff",
  color: "var(--stone-900)", fontSize: 13, fontWeight: 600,
  display: "inline-flex", alignItems: "center", gap: 6,
};
const ghostDownloadBtn = {
  padding: "8px 14px", borderRadius: 8, cursor: "pointer",
  border: "1.5px solid var(--forest-light)", background: "#fff",
  color: "var(--forest-dark)", fontSize: 13, fontWeight: 600,
  display: "inline-flex", alignItems: "center", gap: 6,
};
const primaryDownloadBtn = {
  padding: "9px 14px", borderRadius: 8, cursor: "pointer", border: 0,
  background: "var(--forest)", color: "#fff", fontSize: 13, fontWeight: 600,
  display: "inline-flex", alignItems: "center", gap: 6,
  boxShadow: "0 2px 8px rgba(58,125,68,0.25)",
};

window.SavedScreen = SavedScreen;
