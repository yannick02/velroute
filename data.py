from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Weather:
    icon: str
    temp: int
    rain: int


@dataclass
class SBBConnection:
    duration: str
    transfers: int
    departure: str
    arrival: str


@dataclass
class ScoreBreakdown:
    weather: int
    route: int
    travel: int
    popularity: int


@dataclass
class Destination:
    id: str
    name: str
    canton: str
    discipline: str
    score: int
    distance_km: int
    elevation_m: int
    duration: str
    difficulty: str
    weather: Weather
    sbb: SBBConnection
    arrival: str
    image: str
    image_alt: str
    reason: str
    breakdown: ScoreBreakdown


@dataclass
class RouteVariant:
    id: str
    name: str
    km: int
    hm: int
    level: str
    duration: str
    file: str
    size: str
    date: str


DISCIPLINES = {
    "road":   {"label": "Rennrad",      "short": "Road",   "color": "#3A7D44"},
    "gravel": {"label": "Gravel",       "short": "Gravel", "color": "#E07B39"},
    "mtb":    {"label": "Mountainbike", "short": "MTB",    "color": "#4A9EBC"},
}

DESTINATIONS: list[Destination] = [
    Destination(
        id="lavaux",
        name="Lavaux",
        canton="VD",
        discipline="road",
        score=92,
        distance_km=38,
        elevation_m=520,
        duration="2h 40",
        difficulty="Mittel",
        weather=Weather(icon="sun", temp=22, rain=5),
        sbb=SBBConnection(duration="48 min", transfers=1, departure="09:12", arrival="10:00"),
        arrival="10:00",
        image="https://images.unsplash.com/photo-1527004013197-933c4bb611b3?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200&q=80",
        reason="Perfektes Wetter, ÖV-nah, sanfte Strasse entlang der Reben.",
        breakdown=ScoreBreakdown(weather=95, route=90, travel=88, popularity=94),
    ),
    Destination(
        id="emmental",
        name="Emmental",
        canton="BE",
        discipline="gravel",
        score=86,
        distance_km=52,
        elevation_m=780,
        duration="3h 20",
        difficulty="Mittel",
        weather=Weather(icon="partly", temp=19, rain=15),
        sbb=SBBConnection(duration="1h 02", transfers=1, departure="08:48", arrival="09:50"),
        arrival="09:50",
        image="https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1200&q=80",
        reason="Trockene Schotterwege, gute Erreichbarkeit, ruhige Hügellandschaft.",
        breakdown=ScoreBreakdown(weather=82, route=90, travel=84, popularity=80),
    ),
    Destination(
        id="lenzerheide",
        name="Lenzerheide",
        canton="GR",
        discipline="mtb",
        score=78,
        distance_km=24,
        elevation_m=1240,
        duration="3h 05",
        difficulty="Anspruchsvoll",
        weather=Weather(icon="cloud", temp=14, rain=25),
        sbb=SBBConnection(duration="2h 18", transfers=2, departure="07:32", arrival="09:50"),
        arrival="09:50",
        image="https://images.unsplash.com/photo-1551632811-561732d1e306?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1517649763962-0c623066013b?w=1200&q=80",
        reason="Trockene Trails, technisch fordernd – passt zu deinem Level.",
        breakdown=ScoreBreakdown(weather=70, route=92, travel=60, popularity=88),
    ),
    Destination(
        id="aare",
        name="Aaretal",
        canton="BE",
        discipline="road",
        score=74,
        distance_km=42,
        elevation_m=280,
        duration="2h 30",
        difficulty="Einfach",
        weather=Weather(icon="partly", temp=20, rain=20),
        sbb=SBBConnection(duration="32 min", transfers=0, departure="09:28", arrival="10:00"),
        arrival="10:00",
        image="https://images.unsplash.com/photo-1502786129293-79981df4e689?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1454942901704-3c44c11b2ad1?w=1200&q=80",
        reason="Flache Strecke entlang der Aare, ideal für entspannte Runden.",
        breakdown=ScoreBreakdown(weather=76, route=78, travel=92, popularity=64),
    ),
    Destination(
        id="engadin",
        name="Engadin",
        canton="GR",
        discipline="gravel",
        score=81,
        distance_km=64,
        elevation_m=920,
        duration="4h 10",
        difficulty="Anspruchsvoll",
        weather=Weather(icon="sun", temp=16, rain=5),
        sbb=SBBConnection(duration="3h 12", transfers=2, departure="06:48", arrival="10:00"),
        arrival="10:00",
        image="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=1200&q=80",
        reason="Hochalpine Schotterwege, klares Wetter, längere Anreise lohnt sich.",
        breakdown=ScoreBreakdown(weather=92, route=88, travel=50, popularity=86),
    ),
    Destination(
        id="jura",
        name="Jura-Höhenweg",
        canton="JU",
        discipline="mtb",
        score=55,
        distance_km=36,
        elevation_m=980,
        duration="3h 30",
        difficulty="Mittel",
        weather=Weather(icon="rain", temp=12, rain=65),
        sbb=SBBConnection(duration="1h 48", transfers=1, departure="08:12", arrival="10:00"),
        arrival="10:00",
        image="https://images.unsplash.com/photo-1505228395891-9a51e7e86bf6?w=1200&q=80",
        image_alt="https://images.unsplash.com/photo-1517649763962-0c623066013b?w=1200&q=80",
        reason="Regen am Vormittag – Trails könnten rutschig sein.",
        breakdown=ScoreBreakdown(weather=38, route=70, travel=64, popularity=60),
    ),
]

ROUTE_VARIANTS: dict[str, list[RouteVariant]] = {
    "lavaux": [
        RouteVariant("l-classic",   "Lavaux Klassiker",       38, 520,  "Mittel",       "2h 40", "lavaux-klassiker.gpx",    "84 KB",  "12. Apr 2025"),
        RouteVariant("l-vineyards", "Weinberge-Schleife",     24, 320,  "Einfach",      "1h 30", "lavaux-weinberge.gpx",    "52 KB",  "12. Apr 2025"),
        RouteVariant("l-grand",     "Grand Tour Genfersee",   62, 780,  "Anspruchsvoll","4h 10", "lavaux-grand-tour.gpx",   "138 KB", "12. Apr 2025"),
    ],
    "emmental": [
        RouteVariant("e-hills",     "Hügel & Käser",          52, 780,  "Mittel",       "3h 20", "emmental-huegel.gpx",     "112 KB", "10. Apr 2025"),
        RouteVariant("e-short",     "Kurze Runde Burgdorf",   28, 380,  "Einfach",      "1h 40", "emmental-burgdorf.gpx",   "62 KB",  "10. Apr 2025"),
    ],
    "lenzerheide": [
        RouteVariant("len-flow",    "Rothorn Flow Trail",     14, 480,  "Mittel",       "1h 20", "lenzerheide-rothorn.gpx", "44 KB",  "08. Apr 2025"),
        RouteVariant("len-enduro",  "Enduro-Tour Parpaner",   24, 1240, "Anspruchsvoll","3h 05", "lenzerheide-parpaner.gpx","98 KB",  "08. Apr 2025"),
    ],
    "aare": [
        RouteVariant("a-flat",      "Aare entlang",           42, 280,  "Einfach",      "2h 30", "aaretal-flach.gpx",       "92 KB",  "05. Apr 2025"),
    ],
}

SAVED_DEST_IDS = ["lavaux", "emmental", "lenzerheide", "aare"]


def score_color(score: int) -> str:
    if score >= 80:
        return "#3A7D44"
    if score >= 60:
        return "#E07B39"
    if score >= 40:
        return "#F5C842"
    return "#D94F4F"


def score_label(score: int) -> str:
    if score >= 80:
        return "Ideal"
    if score >= 60:
        return "Gut"
    if score >= 40:
        return "Mittel"
    return "Ungünstig"


def generate_gpx(route: RouteVariant, dest: Destination) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<gpx version="1.1" creator="VeloRoute"
  xmlns="http://www.topografix.com/GPX/1/1">
  <metadata>
    <name>{route.name}</name>
    <desc>{dest.name} · {dest.canton} · {route.duration}</desc>
    <time>2025-04-12T09:00:00Z</time>
  </metadata>
  <trk>
    <name>{route.name}</name>
    <trkseg>
      <trkpt lat="46.5197" lon="6.6323"><ele>372</ele></trkpt>
      <trkpt lat="46.5208" lon="6.6391"><ele>380</ele></trkpt>
      <trkpt lat="46.5224" lon="6.6458"><ele>395</ele></trkpt>
      <trkpt lat="46.5241" lon="6.6521"><ele>412</ele></trkpt>
    </trkseg>
  </trk>
</gpx>"""
