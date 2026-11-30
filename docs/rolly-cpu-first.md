# Rolly-inspired CPU-first implementation

This is an integration of the standalone alpha's core capabilities into Dhanora's established React/TypeScript, FastAPI, PostgreSQL and Alembic stack. Do not deploy a parallel ledger or authentication service.

## Office environment
- Existing Compose services only: database, backend, frontend. No GPU, Ollama, cloud AI or model downloads.
- Accounts, private/shared ledger, INR paise, transfers, voiding and overview remain authoritative.
- Monthly category budgets are persisted and scoped to the current month in Asia/Kolkata. Shared changes require owner/admin. Personal budgets are private.
- Quick text entry is deliberately rule-based, not an LLM. Supported: single explicit expense/income, today/yesterday, decimal INR; unknown category requires selection. No writes or account inference. Review and save through the ordinary transaction form.
- All amounts use integer paise; budgets exclude transfers and voided transactions.

## Deployment
Use the existing .env and Compose configuration; do not overwrite secrets or delete volumes. Back up the development database before upgrading; migration 0005 adds budgets. Run docker compose up -d --build; verify docker compose ps and backend readiness. The frontend remains private on the configured address. Use the existing SSH tunnel / localhost origin configuration.

Tests: docker compose exec backend python -m pytest -q (if pytest is installed; otherwise use the existing development test instructions). To run PostgreSQL integration tests, set DHANORA_RUN_DB_TESTS=1 in the test invocation using the isolated-schema fixture; use a development database only.

## Future home GPU stage
Add an optional inference provider adapter with structured output and an opt-in GPU Compose profile, not a mandatory dependency. Evaluate Ollama and quantized models on the RTX 4080 Super. Reuse the draft contract and existing confirmed transaction endpoint. Voice/receipt extraction, savings goals, recurring bills, imports and enhanced analytics follow. No direct model database writes. No production release until integration and browser tests pass.

## Limitations
Current budget editing is current-month set/update only. No historical budgets, deletion, actual LLM, audio, receipt scanning, or bank connections. This commit is not deployment verification.
