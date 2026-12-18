# ⚡ ChargeIndia — Live EV Charging Hub Discovery & Slot Booking

> **Find Your Next Charge.** Discover nearby EV charging stations across India, check live port availability, and reserve guaranteed fast-charging slots.

---

## 🌟 Key Features

- **Interactive Mapbox + Leaflet Dashboard**
  - Custom status-colored EV markers (`Available`, `In Use`, `Queue`, `Offline`) with live pulse indicators and zoom-based clustering.
  - **Map / Satellite** view switcher, **Light / Dark** theme support, GPS **Near Me** radius search, and automatic CARTO tile fallback.
  - 1-click **Google Maps** turn-by-turn directions from your current location.
- **Instant Slot Booking & Digital Passes**
  - Two-column **Bookings** workspace with live station/connector picker, 7-day date strip, solar/night off-peak tariff discounts, duration selector, and real-time bay counts.
  - Digital passes with copyable booking codes, charger PINs, estimated kWh/cost, and 2-step cancellation.
- **Smart Search & Pill Filtering**
  - Location search with live station suggestions, recently viewed hubs, and city strip (`All India`, `Bengaluru`, `Delhi NCR`, `Mumbai`, `Hyderabad`, `Pune`, `Chennai`, `Kolkata`, `Ahmedabad`, `Jaipur`).
  - Filter by vehicle type (`All EVs`, `Four Wheelers`, `Two Wheelers`), `Free & Fast`, `Budget`, `24/7 Open`, `Available Ports`, `Top Rated`, `Has Cafe`, connector type, network operator, and power (kW).
- **Real-Time Crowd-Sourced Status (WebSockets + Decay Engine)**
  - Live driver check-ins broadcast over WebSockets (`/ws/live-status`) with exponential freshness decay scoring (`Fresh`, `Recent`, `Decaying`, `Stale`).
- **EV Driver Tools**
  - **Range Anxiety Copilot**: Highway trip & SoC planner factoring AC load, traffic, monsoon drag, and elevation.
  - **Savings Calculator**: Monthly EV vs. Petrol/Diesel/CNG cost & CO₂ comparison.
  - **Indian Drain Simulator**: Real-world range modeling vs. ARAI claimed range.
  - **Community Feed, Voice Search & AR Compass**: Driver logs, leaderboards, hands-free search, and camera bearing finder.
  - **Driver Profile**: Lightweight vehicle & city personalization (no forced demo login).

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 19, TypeScript, Tailwind CSS v4, Leaflet, Mapbox Tiles, Lucide Icons, Canvas Confetti |
| **Backend** | FastAPI (Python async), Pydantic v2, WebSockets, Python-Jose (JWT) |
| **Database** | Dual-mode: PostgreSQL (SQLAlchemy Async + `asyncpg` + `JSONB`) with automatic In-Memory fallback |
| **DevOps** | Docker, Docker Compose, Nginx |

---

## 📁 Project Structure

```text
ChargeINDIA-main/
├── backend/
│   ├── app/
│   │   ├── models/          # Pydantic schemas
│   │   ├── routes/          # FastAPI routers (stations, bookings, checkins, copilot, savings, etc.)
│   │   ├── services/        # Decay engine, WebSocket manager, copilot physics, fraud detector
│   │   ├── seeds/           # Seed stations & community data
│   │   ├── config.py        # Backend settings & env vars
│   │   ├── database.py      # PostgreSQL + in-memory geospatial store
│   │   ├── db_models.py     # SQLAlchemy ORM models
│   │   └── main.py          # FastAPI entrypoint
│   ├── Dockerfile
│   ├── requirements.txt
│   └── test_api.py          # Backend unit tests
├── frontend/
│   ├── public/              # PWA manifest, favicon, service worker
│   ├── src/
│   │   ├── components/      # Hero, EVMap, StationCard, BookingsView, BookSlotModal, Copilot, etc.
│   │   ├── context/         # ThemeContext, ToastContext, AuthContext, LiveSocketContext, LanguageContext
│   │   ├── services/        # Axios API client (api.ts)
│   │   ├── types/           # TypeScript interfaces
│   │   ├── utils/           # Google Maps navigation helpers
│   │   ├── App.tsx
│   │   └── index.css
│   ├── .env.example
│   ├── Dockerfile
│   └── package.json
└── docker-compose.yml
```

---

## 💻 Quick Start (Local Development)

### 1. Configure Frontend Environment

Copy `frontend/.env.example` to `frontend/.env` and add your Mapbox public token (`pk.*`):

```env
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000/ws/live-status
VITE_MAPBOX_ACCESS_TOKEN=your_mapbox_public_token_here
```

### 2. Start the Backend (FastAPI)

> PostgreSQL is optional for local development — if unreachable, the backend automatically runs in in-memory mode.

```powershell
cd backend
python -m pip install -r requirements.txt
python test_api.py
python -m uvicorn app.main:app --reload --port 8000
```

- API & Swagger Docs: `http://localhost:8000/docs`

### 3. Start the Frontend (React + Vite)

```powershell
cd frontend
npm install
npm run dev
```

- App URL: `http://localhost:5173`

---

## 🐳 Run with Docker Compose

```powershell
docker-compose up --build
```

- **Frontend**: `http://localhost:5173`
- **Backend API Docs**: `http://localhost:8000/docs`
- **PostgreSQL**: `localhost:5432` (`chargeindia_db`)

---

## 🚀 Deployment Notes

- **Frontend**: Build static assets with `npm run build` inside `frontend/` (`dist/`) and deploy to **GitHub Pages**, **Vercel**, or **Netlify** with `VITE_API_URL`, `VITE_WS_URL`, and `VITE_MAPBOX_ACCESS_TOKEN` configured.
- **Backend**: Deploy `backend/` (via `backend/Dockerfile` or `uvicorn app.main:app --host 0.0.0.0 --port $PORT`) to **Render**, **Railway**, or **Fly.io**.
