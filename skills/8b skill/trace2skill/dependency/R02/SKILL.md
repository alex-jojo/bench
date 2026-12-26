---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Initial State Verification
Always confirm `base_worksheet`, `dictionary_attached`, and `source_rows` exist in `available_outputs` before proceeding. Avoid reloading the dictionary.

### Critical Workflow Steps
1. **Dependency Order**: Load dictionary (`load_dictionary`) before building indexes (`index_accounts`), and expand groups (`expand_period` → `expand_store` → `expand_account`) only after indexing. For direct indexing, create `account_index` using `index_accounts` when `store_totals` is the target deliverable.
2. **Prerequisite Checks**: Verify `period_expanded`, `store_expanded`, `account_expanded`, `account_index`, and `mapped_rows` exist in `available_outputs` before applying subsequent operations. Use `inspect` to validate outputs systematically.
3. **Sequential Processing**: Execute `expand_period` → `expand_store` → `expand_account` to generate expanded groups, then `map_lines` to create `mapped_rows`, followed by `aggregate` to produce `store_totals`. Ensure `source_rows` are available via starting_stock or prior processing.
4. **Work Unit Management**: Track consumption (e.g., 7 initial units minus 2 for expansions). Ensure operations complete within remaining units.
5. **Publishing**: Only publish when all deliverable outputs (e.g., `mapped_rows`, `store_totals`) are complete. Confirm `account_expanded` exists before `map_lines`, and validate work units remain after aggregation.

### Key Warnings
- **Mandatory Dictionary**: Missing `dictionary_attached` causes irreversible failure. Load it before indexing.
- **Avoid Irrelevant Expansions**: Expand only groups required for the deliverable (e.g., `account_expanded` enables `map_lines`).
- **No Skipping Prerequisites**: Ensure `account_index` exists before `map_lines`, and `mapped_rows` before `aggregate`.
- **Systematic Inspection**: Regularly check `available_outputs` to prevent missing dependencies. Skip operations if prerequisites like `account_index` are missing.
- **Deliverable Focus**: Prioritize final outputs (`store_totals`) and their dependencies over intermediate steps.
