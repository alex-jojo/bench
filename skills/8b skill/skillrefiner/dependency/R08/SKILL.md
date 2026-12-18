---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **When the deliverable requires `period_expanded`**, perform `expand_period` first (R08/R01). This unlocks the required output without needing additional expansions.
- **When the deliverable requires `account_expanded` or `store_expanded`**, perform `expand_account` or `expand_store` directly (R08/R02, R08/R03). These suffice as standalone prerequisites for publication.
- **For `source_rows` as a prerequisite**, expand `period → account → store` sequentially (R08/R08). This sequence generates `source_rows` required for subsequent steps like `index_accounts` (R08/R09) and `map_lines`.
- **`load_dictionary` is mandatory** before `map_lines` (R08/R15) and `publish` (R08/R19). Failure to load the dictionary voids the candidate (R08/R12).
- **`expand_account` must precede `index_accounts` and `load_dictionary`** (R08/R11). Performing these in reverse order causes irreversible failure.
- **`store_expanded` is required for publication** (R08/R03, R08/R18). Missing it results in publication rejection.
- **Publication requires `source_rows` to be available** before `mapped_rows` (R08/R16, R08/R20). Mapped rows alone cannot fulfill deliverables.
- **`aggregate` is incompatible** with the worksheet state if `store_totals` are not prerequisites (R08/R17). Use only when `mapped_rows` or `source_rows` are present.

## Exceptions
- **Unresolved dependency chains**: Sequences involving `expand_period` before `expand_store` (R08/R13) or `index_accounts` without `source_rows` (R08/R14) may have untested prerequisites.
- **Conflicting order constraints**: `expand_account` must precede `load_dictionary` (R08/R11), but `load_dictionary` is required for `map_lines` (R08/R15). Resolve by prioritizing `expand_account` first.

## Terminal Acceptance
- **Publication succeeds** only when: 
  - `store_expanded` (R08/R03), `period_expanded` (R08/R01), or `mapped_rows` (R08/R05) are available.
  - `source_rows` is present for deliverables requiring it (R08/R16).
  - `dictionary_attached` is generated via `load_dictionary` (R08/R04, R08/R17).

## Key Observations
- "R08/R01": `expand_period` directly satisfies deliverable without additional steps.
- "R08/R11": `expand_account` must precede `index_accounts` and `load_dictionary`.
- "R08/R16": `source_rows` is mandatory for publication, even if `mapped_rows` exists.
- "R08/R17": `aggregate` is incompatible with unprepared worksheet states.
- "R08/R19": `dictionary_attached` is required before `publish`.

