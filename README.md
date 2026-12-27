# RouteSense

**Know the risk before your shipment moves.** RouteSense is a multi-agent system that predicts delay and risk for a shipment, explains why, and shows it on a world map.

## The problem
Shipments get delayed by weather, port congestion, security incidents and seasonal load. That information is scattered. RouteSense collects it and turns it into one risk score with recommended actions.

Instead of a single prompt, separate agents each study one kind of signal. Their findings are cross-checked before a language model writes the assessment, so every score comes with its reasons.

## What you get
- A risk score and level with the reasons behind it
- Recommended actions, ranked by priority
- Live status of every agent while it works
- The route on a world map
- A precaution mode that simulates a threat and suggests reroutes

## How it works
    Your request → Intake → Router → Signal agents → Validator → Risk (LLM) → Result

| Agent | Job |
|---|---|
| Intake | Reads origin, destination, cargo and days |
| Router | Picks which agents are needed |
| Weather | Destination conditions (OpenWeatherMap) |
| News, Port Intel, Geopolitical | Recent events (Tavily) |
| Historical, Memory | Delay patterns and past analyses (MySQL) |
| Vessel | Route and arrival-time estimate |
| Validator, Confidence | Cross-check signals and rate the result |
| Risk | Writes the assessment (Groq) |
| Precaution | Simulates threats and proposes reroutes |

## Example run
1. Enter **From**, **To**, **Cargo** and **Days**, then press **Analyze**.
2. Watch each agent report its progress.
3. Read the score, risk factors and recommendations, and see the route on the map.
4. Press **Simulate threat**, then **Reroutes**, to compare alternatives.

## Reading the result
| Field | Meaning |
|---|---|
| Risk score | 0 to 100, higher is riskier |
| Risk level | LOW, MODERATE, HIGH or CRITICAL |
| Risk factors | What drove the score, with severity |
| Recommendations | Actions ranked by priority |
| Confidence | How complete and consistent the signals were |

If the language model is unavailable, a rule-based assessment is used instead.

## Tech stack
Python · Flask · MySQL · Groq · OpenWeatherMap · Tavily · HTML, JavaScript and SVG

## Getting started
You need Python 3.12+, MySQL 8 and a Groq API key. Weather and Tavily keys add live data; AISStream is optional.

    pip install -r requirements.txt
    cp .env.example .env      # add your keys and MySQL password
    python web.py             # open http://127.0.0.1:5000

On Windows use `copy` instead of `cp`. Never commit `.env`.

## API
| Method | Path | Body |
|---|---|---|
| POST | /analyze | `{"query": "electronics from Mumbai to Dubai in 7 days"}` |
| GET | /stream/<session_id> | live agent events |
| POST | /threat | `{"origin": "Mumbai", "destination": "Dubai"}` |
| POST | /reroute | same, with optional `threat` |

## Project structure
    web.py            UI server
    server.py         API server
    dashboard.html    Dashboard and offline demo
    app/worker/       Agents and tools
    app/backend/      Config, database and helpers

## Configuration
| Variable | Purpose |
|---|---|
| GROQ_API_KEY, GROQ_MODEL | Language model |
| MYSQL_HOST, PORT, USER, PASSWORD, DATABASE | Database (created on first run) |
| OPENWEATHER_API_KEY | Live weather |
| TAVILY_API_KEY | News and web search |
| AISSTREAM_API_KEY | Optional vessel tracking |

## Troubleshooting
| Problem | Fix |
|---|---|
| `using password: NO` | Create and save `.env` beside `web.py` |
| `Method Not Allowed` | Open `/`, not `/analyze` |
| `Failed to fetch` | Check that exactly one server is running |

## Future scope
- Real shipping lanes on the map
- Stronger news relevance and source checking
- Learning from actual delivery outcomes

## Limitations
- News scoring is keyword based, so check the sources.
- Threats are simulated; reroute costs and times are AI estimates.
- Map lines are approximate, not actual shipping lanes.
- Built to run locally; it has no user authentication.