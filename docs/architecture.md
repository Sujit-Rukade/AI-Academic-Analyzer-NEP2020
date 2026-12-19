# Architecture Direction

## Current implementation

The current system is a functional prototype:

- React calls FastAPI endpoints directly.
- PDF parsing, Excel generation, persistence, and vector indexing run synchronously in the
  API request path.
- SQLite stores JSON blobs plus the generated Excel binary.
- ChromaDB is embedded in the API process.
- The parser is layout-sensitive and returns loosely typed wide rows.
- The RAG workflow retrieves text but does not yet use strongly validated deterministic
  analytics tools.
- The legacy Streamlit application duplicates part of the product workflow.

## Target shape

The target architecture is a modular monolith with explicit internal boundaries and
asynchronous workers:

```text
React frontend
    |
    v
FastAPI application --------------> PostgreSQL
  | versioned API                  relational academic records
  | authn/authz                    migrations
  | validation                     audit metadata
  |
  +-----> object storage: private result PDFs / generated exports
  |
  +-----> queue ----> conversion workers
                       parse -> normalize -> validate -> persist -> index
                          |
                          +--> pgvector/vector index
                          |
                          +--> deterministic analytics tables/services

AI advisor:
  user question -> deterministic analytics tools -> validated facts
                -> constrained LLM composition/explanation
                -> cited response with disclaimers and audit metadata
```

## Module boundaries

- `backend/app/api`: transport-specific request/response handling only.
- `backend/app/domain`: framework-independent academic result contracts.
- `backend/app/services`: application use cases and transactional orchestration.
- `backend/app/repositories`: persistence adapters and queries.
- `backend/app/integrations`: LLM, embedding, vector-store, storage, and queue adapters.
- `backend/app/workers`: asynchronous conversion/indexing/deletion jobs.

Transport, persistence, parser, and AI-provider details should be replaceable without
rewriting the domain model.

## Deliberate non-goals

- Do not split this project into microservices before scale and operational ownership
  justify them.
- Do not put institutions, tenancy, or authorization checks only in the frontend.
- Do not treat vector retrieval as the source of truth for counts, rankings, backlog lists,
  or other structured academic facts.
- Do not use real student records in automated tests or public documentation.
