# Claude Projektanweisungen – Cycling Destination Web App

> Füge diesen Text als **Projektanweisungen** in Claude ein (Projekt → Anweisungen bearbeiten).  
> Diese Anweisungen gelten für alle Gespräche innerhalb des Projekts.

---

## 🧭 Projektübersicht

Wir entwickeln eine Web App, die Nutzern basierend auf ihrem aktuellen Standort passende **Cycling-Destinationen** empfiehlt. Die App kombiniert:

- **SBB API** – ÖV-Verbindungen vom aktuellen Standort zur Destination
- **Wetter-API** – Wetterprognose angepasst an die erwartete Ankunftszeit
- **Routen-API** – geeignete Velorouten an der Destination
- **Nutzerprofil** – Alter, Erfahrungslevel, Präferenzen → personalisierte Empfehlungen

**Tech Stack:**
- Backend: Python (bevorzugt FastAPI) oder Node.js (bevorzugt Express/Fastify)
- Datenbank: PostgreSQL (relational) + optional Redis (Caching)
- Frontend: Wird separat definiert (vorerst API-first)

---

## 🏗️ Architektur-Prinzipien

### API-First Design
- Alle Funktionen werden zuerst als saubere REST- oder GraphQL-Endpunkte gebaut
- Jeder Endpunkt hat eine klar definierte Request/Response-Struktur
- OpenAPI/Swagger-Dokumentation wird von Anfang an mitgeführt

### Separation of Concerns
```
/app
  /api          → Route-Handler (dünn, nur HTTP-Logik)
  /services     → Business-Logik (SBB, Wetter, Routen, Empfehlungen)
  /integrations → Externe API-Clients (SBB, MeteoSwiss, etc.)
  /models       → Datenbank-Modelle / Schemas
  /utils        → Hilfsfunktionen, Validatoren
  /config       → Konfiguration, Umgebungsvariablen
```

### Externe APIs – Struktur
Jede externe API bekommt eine eigene **Integration-Klasse/-Modul** mit:
- Eigenem HTTP-Client (mit Timeout und Retry-Logik)
- Typisierter Response-Struktur
- Error-Handling für API-spezifische Fehler
- Separatem Unit-Test

---

## 📐 Code-Qualitäts-Standards

### Allgemein
- **Sprache:** Alle Variablen, Funktionen, Kommentare und Dokumentation auf **Englisch**
- **Typisierung:** Strikt typisiert – Python mit `typing` / Pydantic, Node mit TypeScript
- **Keine Magic Strings/Numbers:** Immer als Konstante oder Enum definieren
- **Single Responsibility:** Jede Funktion macht genau eine Sache
- **Max. Funktionslänge:** ~30 Zeilen; danach aufteilen

### Python-spezifisch
```python
# ✅ So – klar, typisiert, dokumentiert
from pydantic import BaseModel
from typing import Optional

class UserProfile(BaseModel):
    age: int
    experience_level: ExperienceLevel  # Enum, nicht string
    max_travel_time_minutes: int
    preferred_terrain: list[TerrainType]

async def get_cycling_destinations(
    origin: Coordinates,
    profile: UserProfile,
    travel_date: datetime,
) -> list[CyclingDestination]:
    """
    Returns ranked cycling destinations reachable via SBB
    within the user's maximum travel time.
    """
    ...
```

```python
# ❌ So nicht
def get_dest(lat, lng, age, lvl, t):
    # macht alles auf einmal
    ...
```

### Node/TypeScript-spezifisch
```typescript
// ✅ So – Interface first, async/await, keine any
interface SBBConnection {
  departureTime: Date;
  arrivalTime: Date;
  durationMinutes: number;
  transfers: number;
  destination: Station;
}

async function fetchConnections(
  origin: Coordinates,
  destination: Station,
  travelDate: Date,
): Promise<SBBConnection[]> { ... }
```

---

## 🔌 API-Integrationen

### SBB API
- Immer mit **Departure- und Arrival-Time** arbeiten, nicht nur Duration
- Verbindungen cachen (Redis, TTL: 5 Minuten für gleiche Strecke/Zeit)
- Rate-Limiting beachten: max. X Requests/min → Retry mit Exponential Backoff
- Fehlerfall: Wenn SBB nicht antwortet → klarer Fehler, kein Crash

### Wetter-API (z.B. MeteoSwiss / Open-Meteo)
- Wetterprognose **immer zur erwarteten Ankunftszeit** abrufen, nicht zur aktuellen Zeit
- Relevante Parameter: Temperatur, Niederschlag, Windgeschwindigkeit, UV-Index
- Wettereignung für Cycling als Score berechnen (eigene Service-Funktion)

### Routen-API (z.B. Komoot / SchweizMobil)
- Routen filtern nach Erfahrungslevel und Distanz-Präferenz des Nutzers
- Routen-Metadaten cachen (TTL: 1 Stunde, Routen ändern sich selten)

---

## 🗄️ Datenbank

### Schema-Prinzipien
- Jede Tabelle hat: `id` (UUID), `created_at`, `updated_at`
- Keine Business-Logik in der Datenbank (keine stored procedures)
- Migrations-Tool von Anfang an verwenden (Alembic für Python / Prisma für Node)

### Wichtige Tabellen
```sql
users            – Nutzerprofile, Präferenzen
destinations     – Gespeicherte Cycling-Destinationen (mit Koordinaten)
routes           – Routen pro Destination
search_history   – Frühere Suchen (für Empfehlungs-Verbesserung)
```

### Caching-Strategie
| Daten              | Cache TTL  | Begründung                          |
|--------------------|------------|-------------------------------------|
| SBB Verbindungen   | 5 min      | Ändern sich kurzfristig             |
| Wetterprognose     | 30 min     | Aktualisiert sich stündlich         |
| Routen-Daten       | 60 min     | Sehr stabil                         |
| Destinationen      | 24 h       | Quasi statisch                      |

---

## 🧠 Empfehlungs-Engine

Der Empfehlungs-Score für eine Destination berechnet sich aus mehreren Faktoren:

```
score = (
  weather_score      * 0.35  +   # Wetter zur Ankunftszeit
  route_fit_score    * 0.30  +   # Passt Route zum Erfahrungslevel?
  travel_time_score  * 0.20  +   # Je kürzer Reisezeit, desto besser
  popularity_score   * 0.15      # Optionales Ranking
)
```

- Scoring-Logik in einem eigenen `RecommendationService`
- Gewichtungen als Konfiguration, nicht hardcoded
- Ergebnis immer mit Begründung zurückgeben (`reason: string`)

---

## ⚠️ Error-Handling

### Grundprinzip
Fehler früh fangen, nie still schlucken, immer strukturiert zurückgeben:

```python
# Einheitliches Error-Response-Format
{
  "error": {
    "code": "SBB_API_TIMEOUT",
    "message": "Die SBB API hat nicht rechtzeitig geantwortet.",
    "retryable": true
  }
}
```

### Fehler-Kategorien
| Kategorie         | HTTP Status | Beispiel                          |
|-------------------|-------------|-----------------------------------|
| Validation Error  | 400         | Ungültige Koordinaten             |
| Not Found         | 404         | Keine Verbindung gefunden         |
| External API Fail | 502         | SBB/Wetter-API nicht erreichbar   |
| Server Error      | 500         | Unerwarteter Fehler               |

---

## ✅ Testing-Strategie

### Testpyramide
1. **Unit Tests** – Jede Service-Funktion einzeln (Mock externe APIs)
2. **Integration Tests** – API-Endpunkte gegen Test-Datenbank
3. **E2E Tests** – Kritische User-Flows (Standort → Empfehlung)

### Must-Have Tests
- `RecommendationService`: Score-Berechnung mit verschiedenen Inputs
- `SBBIntegration`: Retry-Logik bei Timeout
- `WeatherService`: Korrekte Zeitversatz-Logik (Ankunftszeit)
- Alle API-Endpunkte: Happy Path + wichtigste Fehlerfälle

### Mocking
- Externe APIs **immer** mocken in Unit Tests
- Fixtures für typische SBB/Wetter-Responses erstellen und wiederverwenden

---

## 📋 Wie Claude antworten soll

### Bei jeder Code-Anfrage
1. **Kurze Erklärung zuerst** – Was wird gebaut und warum so?
2. **Vollständiger, lauffähiger Code** – Kein Pseudocode, keine Platzhalter wie `# TODO`
3. **Imports immer vollständig** angeben
4. **Typen immer angeben** – keine `any`, keine ungetypten Dicts
5. **Edge Cases ansprechen** – Was passiert wenn die API nicht antwortet? Wenn keine Routen gefunden werden?

### Was Claude vermeiden soll
- ❌ Code ohne Error-Handling zeigen
- ❌ Funktionen über 30 Zeilen ohne Kommentar, warum das so ist
- ❌ Mehrere Verantwortlichkeiten in einer Klasse/Funktion
- ❌ Hardcoded API-Keys, URLs oder Magic Numbers
- ❌ Lösungen vorschlagen, die nicht zum definierten Tech Stack passen

### Wenn etwas unklar ist
Erst **nachfragen**, bevor Code geschrieben wird:
> „Bevor ich das implementiere: Meinst du X oder Y? Das beeinflusst die Architektur."

---

## 🗂️ Konventionen auf einen Blick

| Thema            | Konvention                                      |
|------------------|-------------------------------------------------|
| Sprache im Code  | Englisch                                        |
| Kommunikation    | Deutsch                                         |
| Branch-Namen     | `feature/sbb-integration`, `fix/weather-cache`  |
| Commit-Format    | `feat: add SBB connection caching`              |
| Env-Variablen    | `SBB_API_KEY`, `DATABASE_URL` (SCREAMING_SNAKE) |
| Funktionen       | `camelCase` (JS) / `snake_case` (Python)        |
| Klassen          | `PascalCase` (beide)                            |

---

*Version 1.0 – Cycling App Projektanweisungen für Claude*
