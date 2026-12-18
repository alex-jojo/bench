---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Single group expansion**: If the deliverable requires a single group expansion, apply `expand_account`, `expand_store`, or `expand_period` directly. These outputs (`account_expanded`, `store_expanded`, `period_expanded`) are sufficient for publication (evidence: R11/R01-03). Combinations of expansions may also work but are untested.
- **Store totals chain**: For `store_totals`, apply `index_accounts` → `map_lines` → `aggregate` in sequence. `index_accounts` is required for `map_lines`, and `map_lines` is required for `aggregate` (evidence: R11/R07, R11/R10). Expanding groups is optional if their outputs are already in starting_stock.
- **Mapped rows dependency**: `map_lines` requires both `account_index` (from `index_accounts`) and `source_rows`. `source_rows` may be enabled by expanding account/store/period groups (evidence: R11/R08, R11/R15-16). If `source_rows` is already available in starting_stock, mapping may bypass expansion steps.
- **Dictionary loading**: `load_dictionary` is a one-time operation. Reapplying it after `dictionary_attached` is present causes irreversible failure (evidence: R11/R14). Ensure `dictionary_attached` is present before `index_accounts`.
- **Period expansion prerequisite**: `expand_period` must precede publication. Expanding account before period is invalid (evidence: R11/R13, R11/R18). Store and period expansions are prerequisites for `index_accounts` (evidence: R11/R12), but their absence does not confirm missing dictionary/mapping steps.
- **Aggregate dependency**: `aggregate` requires `mapped_rows` as input (evidence: R11/R17). `map_lines` must succeed before `aggregate`.

## Key observations
- **R11/R01-03**: Single group expansions (`account_expanded`, `store_expanded`, `period_expanded`) directly satisfy deliverables without further processing.
- **R11/R04, R11/R07**: `index_accounts` produces `account_index` directly, and `index_accounts` → `map_lines` → `aggregate` is required for `store_totals`.
- **R11/R15-16**: `map_lines` fails without both `account_index` and `source_rows`.
- **R11/R13, R11/R18**: `expand_period` is required for publication; `expand_account` → `expand_period` sequence is invalid.
- **R11/R14**: Redundant `load_dictionary` after `dictionary_attached` causes failure.
- **R11/R17**: `aggregate` fails without `mapped_rows`.

## Conflicts
- **Expand_store prerequisite**: While R11/R02 shows `expand_store` alone works, R11/R11 indicates it may require prior account/period expansion. This dependency remains unresolved.
- **Source_rows availability**: R11/R08 shows `source_rows` appears without explicit expansion steps, but tool descriptions do not clarify its generation. This remains untested.

