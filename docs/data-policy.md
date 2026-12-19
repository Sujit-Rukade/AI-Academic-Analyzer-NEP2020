# Academic Data Policy

## Classification

University result PDFs, student names, seat numbers, PRNs, marks, backlog state, generated
Excel files, SQLite databases, vector embeddings, and AI prompts/responses derived from
those records must be treated as confidential academic data.

## Repository rules

Never commit:

- real student result PDFs;
- files under `local_data/`;
- generated Excel/CSV exports;
- `results.db` or other SQLite database files;
- `student_backlogs.json`, `subject_backlogs.json`, or equivalent generated artifacts;
- `chroma_db/` vector-store contents;
- `.env` files or real API keys;
- screenshots, fixtures, logs, or test snapshots containing real student records.

## Local development

Real PDFs may exist only in ignored local storage such as `local_data/`. They are input
files for local manual verification and are not automatically required by the application
runtime. Upload flows still receive PDFs through the UI/API.

Automated tests must use synthetic or fully anonymized records. Synthetic identities must
use clearly fake names, seat numbers, PRNs, and course codes. A passing test must never
depend on real confidential input data. Binary synthetic parser fixtures may be committed
only under `tests/fixtures/synthetic/`; real or anonymized institutional exports must not
be placed there.

## Production direction

Before production deployment, the system needs:

- authenticated tenant/user access;
- tenant-scoped authorization checks;
- private object storage with controlled retention;
- encryption in transit and at rest;
- audit logging for uploads, reads, exports, deletion, and AI access;
- deletion workflows that cover object storage, relational records, vector embeddings,
  caches, backups, and derived analytics;
- a documented institutional data-processing agreement and retention schedule.

## Incident response

If confidential academic data or credentials are accidentally committed or exposed:

1. Restrict repository or artifact access immediately.
2. Revoke/rotate exposed credentials.
3. Remove the data from the live branch and rewrite or replace affected history/artifacts.
4. Verify direct object URLs, forks, caches, releases, CI artifacts, and deployments.
5. Record scope, timeline, affected data classes, remediation, and preventive controls.
6. Only then continue normal feature work.
