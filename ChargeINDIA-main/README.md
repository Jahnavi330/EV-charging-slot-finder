# ⚡ ChargeIndia — Zapmap for India

> **India's Real-Time EV Charging Discovery, Waze-Style Live Status, and Range Anxiety Copilot Platform.**

Built for Indian roads, Indian traffic chaos, Indian climatic extremes, and Indian EV buyers.

---

## 🌟 Overview

**ChargeIndia** is a real-time, community-powered EV charging station discovery and route planning platform inspired by Zapmap (UK) and reimagined as **"Waze for EV Chargers."**

It solves the two biggest bottlenecks for EV adoption in India:
1. **Stale Charger Data**: Chargers marked "available" on static apps that turn out to be broken, occupied, or blocked by petrol cars (ICEd).
2. **Range Anxiety in Indian Conditions**: ARAI claimed ranges (tested at 25°C with AC off) fail drastically under 44°C summer heat, bumper-to-bumper traffic idle draws, and Western Ghats uphill climbs.

---

## 🚀 Key Features

### 1. 🏎️ The Animated EV Charging Hero
- Layered SVG + CSS animation featuring a side-profile EV SUV idling, a neon charging cable connecting with connection sparks, animated energy particles surging through the cable, a dynamic 0% to 100% battery fill, and a shockwave flash upon full charge.

### 2. 📡 Live Crowd-Sourced Status with Exponential Decay (Waze for EVs)
- **1-Click Driver Check-ins**: Report status (`Working & Free`, `Occupied / Charging`, `Queue Waiting [1-6 cars]`, `Slow Charging Only`, `Broken / Power Outage`, `ICEd - Blocked by Petrol Car`).
- **Decay TTL Engine**: Status confidence decays on an exponential half-life curve (0-20m = *Fresh*, 20-45m = *Recent*, 45-90m = *Decaying*, >90m = *Stale*), guaranteeing fresh live data.
- **Real-Time WebSockets**: Instant updates broadcasted across connected client map pins without refreshing.

### 3. 🤖 Range Anxiety Copilot (AI Engine)
- Models vehicle specifications for Indian EVs (*Tata Nexon EV Max, Curvv EV, Punch EV, Tiago EV, Mahindra XUV400, MG ZS EV, Hyundai Ioniq 5, Ather 450X, Ola S1 Pro*).
- Factors in AC intensity (Off, Eco 24°C, Medium 22°C, High Chill 18°C), traffic crawl delays, monsoon hydrodynamic drag, and ghat elevation.
- Generates plain-language verdicts (*"⚡ Safe to proceed"*, *"🟡 Tight buffer"*, *"🛑 Charge now or you'll fall short by 32 km"*), optimal highway charging stops, and route SoC discharge curves.

### 4. 🌡️ Indian Road Battery Drain Simulator
- Interactive comparison tool demonstrating real-world degradation vs. lab ARAI claimed range.
- Breakdown loss gauges for extreme heat + AC draw, traffic idling, pothole roughness, and ghat gradients.

### 5. 🎙️ Voice-First "Nearest Charger" Mode
- Hands-free Web Speech API integration. Drivers can speak commands (*"Find nearest fast charger"* or *"Find Tata Power 60kW"*) and receive spoken audio responses + auto map navigation.

### 6. 🧭 AR Station Finder (Camera Compass)
- Spatial HUD camera viewfinder simulation with animated compass bearings, distance markers, and directional guidance to the nearest charging hub.

### 7. 🏆 Gamification & City Leaderboards
- Gamified crowdsourcing engine with XP rewards (+50 XP for check-ins, +100 XP for adding stations, +30 XP for reviews).
- Driver tiers: *City Cruiser → Charger Scout → Volt Pioneer → Highway Hero → Kilowatt King*.
- City-wise leaderboards across Bengaluru, Delhi NCR, Mumbai, Hyderabad, and Pune.

### 8. 🛡️ Trust & Safety / ML Fraud Detection
- Lightweight heuristic and pattern moderation engine that flags suspicious negative spam, repetitive promotional links, and competitor sabotage.

### 9. 🌐 Multilingual UI
- Built-in support for 6 Indian languages: **English, Hindi (हिंदी), Kannada (ಕನ್ನಡ), Tamil (தமிழ்), Telugu (తెలుగు), and Marathi (मराठी)**.

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 19, TypeScript, Tailwind CSS, Leaflet.js, Lucide Icons, Canvas Confetti |
| **Backend** | FastAPI (Python async), Pydantic v2, WebSockets, Python-Jose (JWT) |
| **Data Layer** | Dual-Mode: PostgreSQL (SQLAlchemy Async + `asyncpg` + `JSONB`) + Zero-Config In-Memory fallback |
| **PWA** | Web App Manifest, Service Worker offline caching strategy |
| **DevOps** | Docker, Docker Compose, Multi-stage Nginx container builds |

---

## 📁 Repository Structure

```
ChargeINDIA/
├── backend/
│   ├── app/
│   │   ├── models/           # Pydantic schemas (station, checkin, review, user, route)
│   │   ├── routes/           # FastAPI routers (stations, checkins, ai_copilot, admin, etc.)
│   │   ├── services/         # Decay engine, WebSocket manager, Copilot physics, Fraud detector
│   │   ├── seeds/            # Realistic seed data across 6 cities & expressways
│   │   ├── database.py       # Dual-mode PostgreSQL + In-Memory geospatial store
│   │   ├── db_models.py      # SQLAlchemy ORM models for PostgreSQL (JSONB)
│   │   ├── config.py         # Environment configurations
│   │   └── main.py           # FastAPI entrypoint with CORS & WebSockets
│   ├── Dockerfile
│   ├── requirements.txt
│   └── test_api.py           # Backend unit test suite
├── frontend/
│   ├── public/               # PWA icons, manifest.json, sw.js
│   ├── src/
│   │   ├── components/       # Hero animation, EVMap, Drawer, Copilot, Simulator, AR, Voice
│   │   ├── context/          # AuthContext, LiveSocketContext, LanguageContext
│   │   ├── services/         # Axios API client
│   │   ├── types/            # TypeScript interfaces
│   │   ├── App.tsx           # Main application shell
│   │   └── index.css         # Cyber-electric dark styling & keyframe animations
│   ├── Dockerfile
│   ├── nginx.conf
│   └── vite.config.ts
├── docker-compose.yml
└── README.md
```

---

## 💻 Quick Start & Local Setup

### Option 1: Running Locally (Fastest)

#### 1. Backend (FastAPI)
```bash
cd backend
py -m pip install -r requirements.txt
py test_api.py                  # Verify all backend tests pass
py -m uvicorn app.main:app --reload --port 8000
```
API Documentation will be live at: `http://localhost:8000/docs`

#### 2. Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173` in your browser.

---

### Option 2: Running with Docker Compose

```bash
docker-compose up --build
```
- **Frontend App**: `http://localhost:5173`
- **Backend API & Swagger Docs**: `http://localhost:8000/docs`
- **PostgreSQL**: `localhost:5432` (`chargeindia_db`)

---

## 📄 Resume Bullet Points

- **Architected "ChargeIndia"**, an India-first real-time EV charging discovery and community platform leveraging **FastAPI**, **React**, **TypeScript**, **Tailwind CSS**, and **Leaflet.js**, featuring geospatial discovery across 80+ charging hubs in 6 major Indian cities.
- **Engineered an exponential status decay algorithm (Waze-for-EVs)** and real-time **WebSocket pub-sub pipeline**, reducing stale charger data issues by dynamically scoring freshness TTL and broadcasting live check-ins to active drivers.
- **Developed an AI Range Anxiety Copilot & Indian Road Battery Drain Simulator**, modeling vehicle battery capacities, 44°C ambient heat + AC loads, Western Ghats elevation profiles, and bumper-to-bumper traffic crawl losses to optimize highway charging stops.
- **Implemented an ML-driven Trust & Safety fraud detection heuristic** and gamified crowdsourcing engine with badge tiers, city leaderboards, and offline-first PWA caching.
