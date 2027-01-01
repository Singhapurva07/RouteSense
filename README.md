<div align="center">

# 🚢 RouteSense

**Know the risk before your shipment moves.**

A multi-agent system that predicts shipment delay and risk, explains why, and shows it on a world map.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-server-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8-4479A1?logo=mysql&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq-F55036)

[Features](#-features) · [Screenshots](#-screenshots) · [Architecture](#-architecture) · [Quick start](#-quick-start) · [API](#-api)

<img src="docs/images/route-map.png" alt="RouteSense map showing the planned route from Mumbai to Jebel Ali via the Strait of Hormuz" width="900">

</div>

---

## 🎯 The problem

Shipments get delayed by weather, port congestion, security incidents and seasonal load, and that information is scattered. RouteSense collects it and turns it into **one risk score with recommended actions**.

Instead of a single prompt, separate agents each study one kind of signal. Their findings are cross-checked before a language model writes the assessment, so every score comes with its reasons.

## ✨ Features

| | |
|---|---|
| 📊 **Risk score** | 0 to 100, with a level and the reasons behind it |
| ✅ **Recommendations** | Actions ranked by priority |
| 🤖 **Live agent status** | Watch every agent while it works |
| 🗺️ **World map** | See the route at a glance |
| ⚠️ **Precaution mode** | Simulate a threat and compare reroutes |
| 🛟 **Fallback** | A rule-based assessment if the language model is unavailable |

## 📸 Screenshots

> Taken in the built-in offline demo, which replays a shortened, edited sample run (Mumbai → Dubai). They are not live data.

### Agents at work
<img src="docs/images/agents.png" alt="Status cards for each agent in the pipeline">

### Risk report
<img src="docs/images/risk-report.png" alt="Risk score 44 of 100 with risk factors and recommendations">

### Precaution mode
A simulated threat near the Strait of Hormuz, with alternative routes drawn on the map.

<img src="docs/images/reroute-map.png" alt="Map with a simulated threat zone and reroute options">
<img src="docs/images/reroutes.png" alt="List of reroute options">

<details>
<summary><b>See the full dashboard</b></summary>
<br>
<img src="docs/images/dashboard.png" alt="Full RouteSense dashboard">
</details>

## 🏗 Architecture

<img src="docs/images/architecture.png" alt="RouteSense architecture: dashboard, Flask server, intake and router agents, signal agents and their data sources, validator, risk, brain and confidence agents, and precaution mode">

| Agent | Job |
|---|---|
| Intake | Reads origin, destination, cargo and days |
| Router | Picks which agents are needed |
| Weather | Destination conditions (OpenWeatherMap) |
| News, Port Intel, Geopolitical | Recent events (Tavily) |
| Historical, Memory | Delay patterns and past analyses (MySQL) |
| Vessel | Route and arrival-time estimate |
| Validator | Cross-checks the signals |
| Risk | Writes the assessment (Groq) |
| Brain | Generates mitigations |
| Confidence | Rates how complete and consistent the signals were |
| Precaution | Simulates threats and proposes reroutes |

## 🚀 Quick start

### Try the demo (no setup)
Open `dashboard.html` in your browser. No server or API keys are needed.

### Run it live
You need **Python 3.12+**, **MySQL 8** and a **Groq API key**. OpenWeatherMap and Tavily keys add live data; AISStream is optional.

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
pip install -r requirements.txt
cp .env.example .env      # Windows: copy .env.example .env
# add your keys and MySQL password to .env
python web.py             # open http://127.0.0.1:5000
```

> ⚠️ Never commit your `.env` file.

### Example run
1. Enter **From**, **To**, **Cargo** and **Days**, then press **Analyze**.
2. Watch each agent report its progress.
3. Read the score, risk factors and recommendations, and see the route on the map.
4. Press **Simulate threat**, then **Reroutes**, to compare alternatives.

## 📖 Reading the result

| Field | Meaning |
|---|---|
| Risk score | 0 to 100, higher is riskier |
| Risk level | LOW, MODERATE, HIGH or CRITICAL |
| Risk factors | What drove the score, with severity |
| Recommendations | Actions ranked by priority |
| Confidence | How complete and consistent the signals were |

## 🔌 API

| Method | Path | Input |
|---|---|---|
| POST | `/analyze` | `{"query": "electronics from Mumbai to Dubai in 7 days"}` |
| GET | `/stream/<session_id>` | Live agent events |
| POST | `/threat` | `{"origin": "Mumbai", "destination": "Dubai"}` |
| POST | `/reroute` | Same as `/threat`, with optional `threat` |

## 🧰 Tech stack

Python · Flask · MySQL · Groq · OpenWeatherMap · Tavily · HTML, JavaScript and SVG

## 📁 Project structure

```text
.
├── web.py            # UI server
├── server.py         # API server
├── dashboard.html    # Dashboard and offline demo
├── app/
│   ├── worker/       # Agents and tools
│   └── backend/      # Config, database and helpers
└── docs/images/      # README images
```

## ⚙️ Configuration

| Variable | Purpose |
|---|---|
| `GROQ_API_KEY`, `GROQ_MODEL` | Language model |
| `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DATABASE` | Database (created on first run) |
| `OPENWEATHER_API_KEY` | Live weather |
| `TAVILY_API_KEY` | News and web search |
| `AISSTREAM_API_KEY` | Optional vessel tracking |

## 🩺 Troubleshooting

| Problem | Fix |
|---|---|
| `using password: NO` | Create and save `.env` beside `web.py` |
| `Method Not Allowed` | Open `/`, not `/analyze` |
| `Failed to fetch` | Check that exactly one server is running |

## 🔭 Future scope
- Real shipping lanes on the map
- Stronger news relevance and source checking
- Learning from actual delivery outcomes

## ⚠️ Limitations
- News scoring is keyword based, so check the sources.
- Threats are simulated; reroute costs and times are AI estimates.
- Map lines are approximate, not actual shipping lanes.
- Built to run locally; it has no user authentication.
