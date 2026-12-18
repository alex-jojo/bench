---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs are available before performing expansion operations. Check available_outputs after each step to ensure all prerequisites (like mapped_rows) are present before attempting to expand groups. Follow this sequence: 1. Index accounts (index_accounts) 2. Load dictionary (load_dictionary) 3. Expand necessary groups (only after dependencies are met) 4. Map lines (map_lines) 5. Aggregate results (aggregate) 6. Publish final output. Before expanding groups, inspect available_outputs to verify exposure status. Validate all required outputs (e.g., dictionary) are present. Failure to complete required outputs like source_rows will cause irreversible termination. Ensure mapping (map_lines), expansion (expand_*), and aggregation (aggregate) are performed in sequence before publishing.


## Learning objective

## Critical workflow pattern
1. Load dictionary → 2. Inspect dictionary attachment → 3. Perform required operations → 4. Publish only when all outputs are verified
## Critical Workflow Steps
1. **Mandatory Sequence**: Execute operations in order - `load_dictionary` → `map_lines` → `aggregate`. Missing steps prevent deliverables like `store_totals`.
2. **Prerequisite Checks**: Always inspect `available_outputs` before dependent operations (e.g., `map_lines` requires `dictionary_attached`).
3. **Tool Validation**: Confirm tool outputs match deliverables (e.g., `map_lines` → `mapped_rows`, `aggregate` → `store_totals`).
4. **Systematic Inspection**: Use `inspect` after every operation to track progress and verify prerequisites like `account_index` or `period_expanded`.
5. **Final Verification**: Only publish when all required outputs (e.g., `period_expanded`, `store_expanded`, `account_expanded`) are explicitly present and match deliverable specifications.
