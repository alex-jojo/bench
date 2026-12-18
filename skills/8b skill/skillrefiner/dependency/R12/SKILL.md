---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules

### Mandatory prerequisites
- **load_dictionary** must be called first to produce `dictionary_attached` (required for all mapping and publication steps). Failure to call it voids the candidate (R12/R19).
- **expand_period** must precede **map_lines** to unlock `source_rows` (R12/R09, R12/R15).
- **period_expanded** is required for publication (R12/R18) and **map_lines** (R12/R05).

### Deliverable-specific paths
1. **Direct expansion**:
   - If deliverable is `account_expanded`, `store_expanded`, or `period_expanded`, expand the corresponding group (`expand_account`, `expand_store`, or `expand_period`) directly. These outputs satisfy the deliverable without additional steps (R12/R01, R12/R02, R12/R03).
   - **Exception**: `expand_store` requires `mapped_rows` as a prerequisite (R12/R11).

2. **Mapped rows path**:
   - After `load_dictionary`, perform `expand_period` to generate `source_rows`.
   - Then call **map_lines** (requires `dictionary_attached` and `period_expanded`) to produce `mapped_rows` (R12/R05, R12/R10).
   - **Aggregate** (`store_totals`) requires `mapped_rows` as input (R12/R07) but is not mandatory for all deliverables (R12/R17).

3. **Indexing path**:
   - **expand_account** is required for **index_accounts** (R12/R14).
   - `index_accounts` produces `account_index`, which is a prerequisite for `map_lines` (R12/R09).

### Terminal acceptance
- **Publish** only when:
  - `dictionary_attached` is present (mandatory for publication).
  - Deliverable-specific outputs (e.g., `period_expanded`, `mapped_rows`, or expanded groups) are available.
  - No prerequisites are missing (e.g., `source_rows` for `map_lines`).

### Unresolved dependencies
- Whether **aggregate** is always required for deliverables (R12/R17).
- Whether **expand_account** is mandatory for `index_accounts` (R12/R14) or if `account_expanded` alone suffices.

