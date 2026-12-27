---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: 1) Load dictionary, 2) Expand period, 3) Expand store, 4) Expand account, 5) Index accounts, 6) Map lines, 7) Aggregate, 8) Publish. Verify initial state contains base_worksheet, account_expanded, period_expanded, store_expanded, source_rows, and dictionary_attached before starting. Use inspect after each operation to confirm output availability before proceeding.

DO NOT skip dictionary attachment or account indexing. Validate that period_expanded, store_expanded, and account_expanded are available before publishing. Check that 'base_worksheet' and 'dictionary_attached' are present in initial state. Validate 'mapped_rows' exists in available_outputs before publication.

### Key Steps
1. Confirm initial state with `inspect` (verify base_worksheet and dictionary_attached)
2. Apply `index_accounts` if account_index is not present
3. Expand period → store → account groups sequentially (`expand_period` → `expand_store` → `expand_account`)
4. Verify output availability after each expansion (period_expanded, store_expanded, account_expanded)
5. Apply `map_lines` only after account_expanded is confirmed
6. Publish when worksheet meets target deliverable (e.g., store_totals generated)

**Critical Checks**
- Do not apply operations without confirming prerequisites
- Use `inspect` after each expansion to validate outputs
- Track calls/work units to avoid exceeding limits
