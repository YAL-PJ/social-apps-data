# Content Performance Dashboard

A local Streamlit dashboard for recording cross-platform social posts and turning their performance data into comparable metrics and practical content insights.

## Overview

Social analytics are often split across platform-specific dashboards. This project explores a platform-neutral workflow: enter post data once, persist it in a normalized SQLite schema, and analyze it through a shared set of Pandas transformations and Streamlit views.

I built the dashboard UI, persistence layer, analytics pipeline, recommendation rules, connector interfaces, and tests. The current proof of concept uses manual data entry; the platform collector modules define future integration boundaries but do not call external APIs.

## Features

- Manual capture of metadata and performance metrics for YouTube, Instagram, Facebook, TikTok, Threads, and X content
- Overview KPIs, platform totals, daily view trends, and top-post ranking
- Filtering and aggregation by platform, topic, hook, content type, and publishing day
- Derived engagement rate, views-per-second, and composite performance score
- Rule-based recommendations based on leading topics, hooks, and engagement/watch-time thresholds
- Local SQLite persistence with upsert behavior for posts that have a platform post ID

## Technical Highlights

- **Separation of concerns:** Streamlit pages handle presentation, `utils/database.py` owns persistence, and `utils/analytics.py` contains reusable DataFrame transformations. This keeps calculations testable without launching the UI.
- **Normalized persistence:** posts from different platforms share one schema. A unique `(platform, post_id)` constraint enables idempotent updates when an external ID is available, while records without one remain valid manual entries.
- **Defensive analytics:** numeric inputs are coerced, missing values default to zero, and zero denominators are replaced before calculating rates. Empty datasets return stable shapes and UI-safe summary values.
- **Transparent scoring:** the composite score uses normalized views (70 points), engagement rate capped at 20% (up to 30 points), and normalized follower gains (10 points). It is a heuristic for comparison within the loaded dataset, not a predictive model.
- **Extensible collection boundary:** a shared collector protocol and normalized result type establish a contract for future sources. Every platform implementation currently returns an explicit “not implemented” result instead of simulating integration.
- **Focused tests:** unit tests cover aggregation, enrichment, ranking, and a temporary-database write/read round trip.

## Architecture

```mermaid
flowchart LR
    U[Manual post entry] --> UI[Streamlit app and pages]
    UI --> DB[SQLite persistence layer]
    DB --> S[(Local SQLite database)]
    S --> DB
    DB --> A[Pandas analytics layer]
    A --> UI
    C[Collector interface and placeholders] -. future data sources .-> DB
```

`app.py` initializes the database and provides data entry plus the summary view. Streamlit discovers the three modules in `pages/` as additional dashboard screens. Each screen loads records through the database module, enriches them through the analytics module, and renders tables or charts. SQLite data is created locally under `data/` by default and excluded from version control.

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly Express
- SQLite (`sqlite3`)
- python-dotenv
- pytest (test suite)

## Getting Started

Prerequisite: a Python installation with `venv` and `pip` available.

1. Create and activate a virtual environment.

   macOS/Linux:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install the declared runtime dependencies.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run the dashboard.

   ```bash
   streamlit run app.py
   ```

The app creates `data/dashboard.db` and its tables on first use. `DATABASE_PATH` can optionally override that location; `.env.example` documents the setting. The API token variables in that file are reserved for unimplemented collectors and are not required for the current workflow.

The repository includes pytest tests, but pytest is not declared in `requirements.txt`; install it separately before running:

```bash
python -m pip install pytest
python -m pytest
```

## Demo

Screenshot coming soon.

## Project Status

**Proof of Concept.** Manual entry, local persistence, dashboard analysis, and rule-based recommendations are implemented. Platform API collection is not implemented; the existing collector modules are placeholders. Planned work includes CSV import, editable records, account-snapshot collection, official API integrations, scheduled reporting, and more rigorous scoring once historical data is available.

## What I Learned

- A common data model isolates analytics from platform-specific payloads and makes incremental connector work possible without redesigning the dashboard.
- Analytics code becomes easier to validate when enrichment and aggregation are pure DataFrame operations rather than UI callbacks.
- Ranking heuristics need explicit weights and limits; documenting the score prevents a convenient comparison tool from being mistaken for a statistically validated model.
- Manual entry is useful for validating schema and analysis workflows before accepting the authentication, quota, and payload complexity of multiple social APIs.
