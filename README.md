# AI Academic Analyzer — NEP 2020

Academic result analysis platform for university result PDFs. The application converts
tabular PDF results into Excel analytics, backlog summaries, performance dashboards, and
an AI-assisted academic advisor workflow aligned with NEP 2020 outcome analysis goals.

> Status: functional prototype being hardened toward production. The React + FastAPI
> application is the production direction. The Streamlit interface is a legacy prototype
> and is not part of the production deployment path.

## Current capabilities

- Upload university result PDFs through a React interface.
- Parse student/course tables into a wide Excel workbook.
- Calculate student and subject backlog summaries.
- Persist conversion history locally in SQLite.
- Display dashboard metrics, distributions, and top-performer tables.
- Ask questions against indexed conversion content through a RAG workflow.

## Production-hardening baseline

This repository now has the first engineering baseline for production work:

- `pyproject.toml` and `uv.lock` as the Python dependency source of truth.
- `requirements.txt` generated as a pip-compatible production dependency export.
- Typed environment configuration through `backend/app/core/config.py`.
- `.env.example` documenting safe local configuration.
- Initial `backend/app` modular package boundaries.
- Canonical parser domain models in `backend/app/domain/result_models.py`.
- Synthetic-only parser contract fixtures under `tests/fixtures`.
- Python quality tooling: Ruff, mypy, pytest, and coverage configuration.
- Frontend quality tooling: ESLint, Prettier, TypeScript checking, and Vitest.

This baseline is intentional infrastructure. Large parser, database, authentication, and
asynchronous-job redesigns are subsequent phases.

## Repository layout

```text
backend/app/
  api/             future versioned API route modules
  core/            configuration and logging bootstrap
  domain/          canonical academic result models
  integrations/    future external-service adapters
  repositories/    future persistence adapters
  services/        future application services/use cases
  workers/         future asynchronous job workers
frontend/          React production interface
tests/             Python tests and synthetic fixtures
docs/              architecture and data-handling documentation
api.py             current FastAPI compatibility entry point
app.py             legacy Streamlit prototype
result_parser.py   current PDF parser implementation
rag_agent.py       current RAG question-answering implementation
rag_ingest.py      current vector indexing implementation
db.py              current SQLite compatibility persistence layer
```

## Prerequisites

- Python 3.11 or 3.12; Python 3.12 is the local interpreter contract in `.python-version`
- [`uv`](https://docs.astral.sh/uv/) for Python dependency management
- Node.js 20.19+ or 22.12+ and npm 10+ (Node 24 is the local reference version)
- A Google API key only if using the AI advisor

## Backend setup

From the repository root:

```bash
uv sync --frozen --group dev
cp .env.example .env
```

That installs the core parser/API environment without heavyweight AI dependencies. For the
full current application including the AI advisor compatibility implementation:

```bash
uv sync --frozen --group dev --extra ai
```

Edit `.env` locally. In particular:

- Do not commit `.env`.
- Set `GOOGLE_API_KEY` only if using the AI advisor.
- Keep `CORS_ORIGINS` restricted to known frontend origins.
- In production, add the deployed frontend origin rather than using `*`.

Run the API:

```bash
uv run uvicorn backend.app.main:app --reload
```

The API listens on `http://localhost:8000` by default.

### pip-compatible installation

`pyproject.toml`/`uv.lock` are authoritative. For environments that cannot use uv,
`requirements.txt` is a generated core production-runtime export:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows PowerShell/cmd
# source .venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
uvicorn backend.app.main:app --reload
```

The core export intentionally excludes development tools, AI dependencies, and the optional
Streamlit prototype. `requirements-ai.txt` is the generated core-plus-AI compatibility
export for environments that explicitly need the current RAG implementation.

## Frontend setup

```bash
cd frontend
cp .env.example .env
npm ci
npm run dev
```

The Vite development server normally listens on `http://localhost:5173`. `VITE_API_URL`
defaults to `http://localhost:8000` for local development and must be set to the deployed
API origin when building the production frontend.

## Verification commands

Backend, from the repository root:

```bash
uv run pytest
uv run ruff check .
uv run mypy backend/app
uv run python -m compileall api.py app.py db.py rag_agent.py rag_ingest.py result_parser.py backend
uv run python scripts/coverage_report.py
uv run pip-audit -r requirements.txt
```

`requirements.txt` is the core runtime audit surface and is currently clean. When the AI
extra is used, also run `uv run pip-audit -r requirements-ai.txt`; that compatibility
dependency graph currently has the documented upstream Chroma/orjson findings in
`docs/security-notes.md`. Treat any additional finding as a release blocker.

Frontend, from `frontend/`:

```bash
npm run lint
npm run typecheck
npm run test
npm run build
```

## Legacy Streamlit prototype

The Streamlit application is retained temporarily for comparison and migration validation.
It is optional and is not the production path. To install its additional dependencies:

```bash
uv sync --frozen --group dev --extra ai --extra prototype
uv run streamlit run app.py
```

The legacy prototype is expected to be archived after React reaches feature parity and the
parser correctness phase is complete.

## Data policy

Real student result PDFs and derived result artifacts are confidential input data. They
must never be committed to Git or uploaded to public storage.

Use ignored local storage for source PDFs:

```text
local_data/
```

Generated artifacts such as `results.db`, `chroma_db/`, Excel outputs, and backlog JSON
files are also ignored and must remain local unless a future controlled backend storage
implementation explicitly handles them. See `docs/data-policy.md`.

## Security notes

The frontend dependency audit currently reports zero known vulnerabilities. The Python AI
dependency graph has unresolved upstream vulnerabilities in embedded Chroma/orjson with no
fixed releases available at the last review date; the production remediation is the planned
move away from embedded Chroma plus stronger tenant isolation. See
`docs/security-notes.md` before considering any real deployment.

## Dependency management

Update Python dependencies deliberately. `tool.uv.exclude-newer` is a supply-chain review
control: move that cutoff forward intentionally before upgrading, then inspect the lockfile
diff rather than silently resolving brand-new package releases.

```bash
uv lock --upgrade
uv sync --frozen --group dev --extra ai
uv export --frozen --no-dev --no-hashes -o requirements.txt
uv export --frozen --no-dev --no-hashes --extra ai -o requirements-ai.txt
```

Before merging dependency updates, run the backend and frontend verification commands and
review security-audit output. Do not update dependencies only because newer versions exist;
updates should be tied to security, compatibility, or a measured maintenance need.

## Architecture direction

The target architecture is a secure modular monolith with asynchronous workers, not a
microservice fleet. See `docs/architecture.md` for the current and target boundaries.
