# Security Notes

Last dependency review: 2026-12-19.

## Frontend

`npm audit` reports zero known vulnerabilities after the Phase A dependency update.
Dependency versions are pinned through `frontend/package-lock.json`.

## Python / AI dependencies

`pip-audit -r requirements.txt` reports no known vulnerabilities in the core parser/API
runtime. The heavyweight AI compatibility dependencies are now isolated in the optional
`ai` extra and the separate `requirements-ai.txt` export.

`pip-audit -r requirements-ai.txt` currently reports known vulnerabilities in `chromadb`
1.5.9 and its transitive `orjson` 3.13.0 dependency. No fixed upstream versions were
available at the time of review.

Reported Chroma IDs: PYSEC-2026-311, PYSEC-2026-3813, PYSEC-2026-3814, and
PYSEC-2026-3815. Reported orjson IDs: PYSEC-2026-4403, PYSEC-2026-4404, PYSEC-2026-4405,
and PYSEC-2026-4406.

Current risk interpretation:

- The application uses embedded `chromadb.PersistentClient`; it does not intentionally
  expose a Chroma server API.
- Several published Chroma vulnerabilities concern server-side authentication/tenancy
  endpoints, so they are not directly reachable in the current embedded usage.
- `orjson` is not used directly by application code, but it is present through Chroma.
  Uploaded PDFs and derived content must still be treated as untrusted input.
- This is not acceptable as a final production posture.

Required remediation direction:

1. Treat the current RAG stack as a compatibility implementation only.
2. Prioritize the planned migration from embedded Chroma to PostgreSQL/pgvector or another
   reviewed vector-store architecture.
3. Re-run `pip-audit` on every dependency update and before deployment.
4. Do not expose a Chroma server endpoint publicly.
5. Do not process real multi-tenant institutional data until authentication,
   tenant isolation, storage controls, deletion workflows, and dependency remediation are
   complete.

The presence of these upstream vulnerabilities is one reason parser correctness,
PostgreSQL migration, deterministic analytics tools, and AI re-architecture are higher
priority than cosmetic feature work.
