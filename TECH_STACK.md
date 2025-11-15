# Technical Stack & APIs

**Backend:** Django REST Framework with Python 3.9, using django-cors-headers for cross-origin requests and python-decouple for environment variable management, exposing RESTful endpoints for risk analysis, earthquake data, wildfire data, and health checks.

**External APIs:** Integrates USGS Earthquake API for seismic event data and NASA FIRMS API for wildfire detection, with Anthropic Claude API (claude-3-sonnet-20240229) providing AI-powered combined risk analysis including risk scores, financial impact projections, timeline probabilities, and adaptation recommendations.

**Frontend:** Vanilla JavaScript frontend with Chart.js for visualizations, Tailwind CSS for styling, and geocoding via OpenStreetMap Nominatim for address-to-coordinate conversion.

