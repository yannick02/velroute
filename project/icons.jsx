// Lucide-style line icons rendered inline. 24px stroke 1.75 unless overridden.
const Icon = ({ name, size = 20, color = "currentColor", strokeWidth = 1.75, style = {} }) => {
  const props = {
    width: size, height: size, viewBox: "0 0 24 24",
    fill: "none", stroke: color, strokeWidth, strokeLinecap: "round", strokeLinejoin: "round",
    style
  };
  switch (name) {
    case "search": return (
      <svg {...props}><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
    );
    case "map-pin": return (
      <svg {...props}><path d="M12 21s-7-7.5-7-12a7 7 0 1 1 14 0c0 4.5-7 12-7 12Z"/><circle cx="12" cy="9" r="2.5"/></svg>
    );
    case "navigation": return (
      <svg {...props}><path d="M3 11 21 4l-7 17-2-8-9-2Z"/></svg>
    );
    case "calendar": return (
      <svg {...props}><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>
    );
    case "clock": return (
      <svg {...props}><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>
    );
    case "arrow-left": return (
      <svg {...props}><path d="M19 12H5M11 18l-6-6 6-6"/></svg>
    );
    case "arrow-right": return (
      <svg {...props}><path d="M5 12h14M13 6l6 6-6 6"/></svg>
    );
    case "chevron-down": return (
      <svg {...props}><path d="m6 9 6 6 6-6"/></svg>
    );
    case "chevron-right": return (
      <svg {...props}><path d="m9 6 6 6-6 6"/></svg>
    );
    case "info": return (
      <svg {...props}><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>
    );
    case "close": return (
      <svg {...props}><path d="M18 6 6 18M6 6l12 12"/></svg>
    );
    case "filter": return (
      <svg {...props}><path d="M3 5h18M6 12h12M10 19h4"/></svg>
    );
    case "sun": return (
      <svg {...props}><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4 12H2M22 12h-2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/></svg>
    );
    case "cloud": return (
      <svg {...props}><path d="M7 18a5 5 0 1 1 1.5-9.8A6 6 0 0 1 20 11.5 4 4 0 0 1 18 18Z"/></svg>
    );
    case "partly": return (
      <svg {...props}><circle cx="8" cy="9" r="3"/><path d="M8 3v1M3 9H2M5 6 4 5M11 6l1-1M5 12l-1 1"/><path d="M11 19a4 4 0 1 1 1-7.7 5 5 0 0 1 9.5 1.7A3.5 3.5 0 0 1 19 19Z"/></svg>
    );
    case "rain": return (
      <svg {...props}><path d="M7 15a5 5 0 1 1 1.5-9.8A6 6 0 0 1 20 8.5 4 4 0 0 1 18 15Z"/><path d="M9 19v2M13 18v3M17 19v2"/></svg>
    );
    case "wind": return (
      <svg {...props}><path d="M3 8h12a3 3 0 1 0-3-3M3 12h17a3 3 0 1 1-3 3M3 16h11a3 3 0 1 1-3 3"/></svg>
    );
    case "droplet": return (
      <svg {...props}><path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11Z"/></svg>
    );
    case "thermometer": return (
      <svg {...props}><path d="M14 4a2 2 0 1 0-4 0v10a4 4 0 1 0 4 0Z"/><path d="M12 14V6"/></svg>
    );
    case "train": return (
      <svg {...props}><rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 17l-2 4M15 17l2 4"/><circle cx="9" cy="14" r=".6" fill="currentColor"/><circle cx="15" cy="14" r=".6" fill="currentColor"/></svg>
    );
    case "bike": return (
      <svg {...props}><circle cx="5.5" cy="17.5" r="3.5"/><circle cx="18.5" cy="17.5" r="3.5"/><path d="m6 17 4-9h4l3 6M10 8l-2-3H6M14 8h3"/></svg>
    );
    case "bike-road":
    case "road": return (
      <svg {...props} strokeWidth="2">
        <circle cx="6" cy="17" r="4"/>
        <circle cx="18" cy="17" r="4"/>
        <path d="M6 17 11 8h4l3 9"/>
        <path d="M11 8 9.5 5.5"/>
        <path d="M14.5 5.5h-3"/>
        <path d="M14.5 5.5c1.5 0 2 1 2 2 0 1.2-1 2-2.5 2"/>
      </svg>
    );
    case "bike-gravel":
    case "gravel": return (
      <svg {...props} strokeWidth="2">
        <circle cx="6" cy="17" r="4.2"/>
        <circle cx="18" cy="17" r="4.2"/>
        <path d="M6 17 11 8h4l3 9"/>
        <path d="M11 8 9 5.5"/>
        <path d="M13.5 5.5h-3"/>
        <path d="M13.5 5.5c1.6 0 1.6 2.5 0 2.5"/>
        <rect x="14" y="11.5" width="3.5" height="3.5"/>
      </svg>
    );
    case "bike-mtb":
    case "mtb": return (
      <svg {...props} strokeWidth="2">
        <circle cx="6" cy="17" r="4.2"/>
        <circle cx="18" cy="17" r="4.2"/>
        <path d="M6 17 11 8h4l3 9"/>
        <path d="M11 8V4.5"/>
        <path d="M9.5 8V4.5"/>
        <path d="M8.5 4.5h4"/>
        <path d="M14.5 8V4.5"/>
        <path d="M13 4.5h3"/>
      </svg>
    );
    case "mountain": return (
      <svg {...props}><path d="M3 20 10 8l4 6 2-3 5 9Z"/></svg>
    );
    case "ruler": return (
      <svg {...props}><path d="M3 17 17 3l4 4L7 21Z"/><path d="M7.5 12.5 9 14M11 9l1.5 1.5M14.5 5.5 16 7"/></svg>
    );
    case "flame": return (
      <svg {...props}><path d="M12 3s5 4 5 9a5 5 0 0 1-10 0c0-2 1-3 1-3s1 2 3 2c0-3 1-5 1-8Z"/></svg>
    );
    case "user": return (
      <svg {...props}><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>
    );
    case "settings": return (
      <svg {...props}><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3h0a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8v0a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1Z"/></svg>
    );
    case "share": return (
      <svg {...props}><path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7M16 6l-4-4-4 4M12 2v14"/></svg>
    );
    case "download": return (
      <svg {...props}><path d="M4 17v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3M7 11l5 5 5-5M12 16V3"/></svg>
    );
    case "heart": return (
      <svg {...props}><path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10Z"/></svg>
    );
    case "trail": return (
      <svg {...props}><path d="M5 21c2 0 2-3 4-3s2 3 4 3 2-3 4-3 2 3 4 3"/><path d="M9 6l3-3 3 3M12 3v8"/></svg>
    );
    case "logo": return (
      <svg width={size} height={size} viewBox="0 0 32 32" fill="none">
        <circle cx="16" cy="16" r="15" stroke={color} strokeWidth="1.75"/>
        <path d="M10 21l3-7 3 4 4-9" stroke={color} strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
        <circle cx="10" cy="21" r="1.6" fill={color}/>
        <circle cx="20" cy="9" r="1.6" fill={color}/>
      </svg>
    );
    default: return null;
  }
};

window.Icon = Icon;
