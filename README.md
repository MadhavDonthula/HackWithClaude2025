# DisasterGuard API

DisasterGuard AI is a multi-hazard climate risk intelligence platform focused on real-time earthquake and wildfire awareness, AI-powered scenario planning, and financial impact modeling.

## Features
- Real-time earthquake tracking from the USGS feed
- NASA FIRMS wildfire detections with intensity scoring
- AI-assisted (Claude) multi-hazard risk narrative and adaptation guidance
- Financial impact projections and ROI-ranked adaptation backlog

## APIs
- **USGS Earthquake API**: public access, geojson feed (no auth)
- **NASA FIRMS API**: requires free MAP key (CSV bounding box endpoint)
- **Anthropic Claude**: used for compound risk synthesis

## Getting Started
1. Clone the repository: `git clone <repo-url>`
2. Create a virtual environment: `python -m venv venv`
3. Activate it:
   - macOS/Linux: `source venv/bin/activate`
   - Windows: `venv\\Scripts\\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and set your keys/secrets
6. Apply migrations: `python manage.py migrate`
7. Start the dev server: `python manage.py runserver`

## Environment Variables
Copy `.env.example` and configure:
- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- `NASA_FIRMS_API_KEY`
- `ANTHROPIC_API_KEY`
- `CORS_ALLOWED_ORIGINS`

## API Documentation
### POST /api/analyze-risk/
Payload:
```json
{
  "address": "Oakland, CA",
  "radius": 50,
  "earthquake_days": 30,
  "wildfire_days": 7
}
```
Response includes aggregate risk score, hazard listings, financial impacts, adaptation recommendations, and Claude narrative.

### GET /api/earthquakes/
`/api/earthquakes/?latitude=37.77&longitude=-122.42&radius=75&days=45`

### GET /api/wildfires/
`/api/wildfires/?latitude=37.77&longitude=-122.42&radius=75&days=7`

### GET /api/health/
Returns service metadata for uptime probes.

## Frontend
A React-based dashboard (ports 3000 or 5173) plugs into these endpoints. Frontend scaffolding will be added by the teammate responsible for UI.

## Getting API Keys
- NASA FIRMS MAP key: https://firms.modaps.eosdis.nasa.gov/api/map_key/
- Anthropic Claude: https://console.anthropic.com/
