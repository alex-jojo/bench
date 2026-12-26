---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Prerequisite Validation
- `map_lines` requires `dictionary_attached`
- `aggregate` produces required `store_totals` deliverable
- Never publish without completing all processing steps
- Avoid operations that overwrite deliverable outputs unless explicitly needed

### Validation Before Publication
1. Confirm all required outputs (e.g., `period_expanded`, `mapped_rows`) exist in `available_outputs`
2. Use `inspect` after each step (e.g., after `expand_period`) to catch missing expansions early
3. Only publish when worksheet meets deliverable requirements

### Redundancy Prevention
- Prioritize tools producing target outputs (`load_dictionary`) over expansions
- Skip `map_lines`/`aggregate` if `source_rows` is already available
- Avoid unnecessary expansions that don't contribute to deliverables


## Learning objective

## Critical Workflow Steps
1. **Inspect first**: Use `inspect` to verify starting outputs like `account_index` and available work units
2. **Expand in order**: Perform `expand_account` before `expand_store` to establish dependency chains
3. **Load dictionary first**: Attach dictionary before any group expansions or mappings
4. **Process sequence**: Dictionary → Expand groups (period/account/store) → Map lines → Aggregate totals → Publish
5. **Validate outputs**: Confirm `dictionary_attached`, `mapped_rows`, and `store_totals` exist before publishing