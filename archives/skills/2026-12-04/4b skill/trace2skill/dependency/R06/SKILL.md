---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Start with base_worksheet to derive source_rows
2. Always follow this tool sequence: load_dictionary → index_accounts → expand_period → expand_store → map_lines → aggregate → publish
3. Verify prerequisites: Check if an operation's inputs are available before applying it. Skip load_dictionary if dictionary_attached is already present.
4. Use inspect after each key step (load_dictionary, expand_store, map_lines) to confirm outputs exist.
5. Reuse pre-existing outputs like account_expanded, period_expanded, and store_expanded from starting stock.
6. Validate store_totals match deliverable requirements before publishing.
7. For map_lines: 1. Verify account_index exists via inspect 2. Ensure index_accounts has completed 3. Only apply map_lines after these checks.
8. Publish only when all required data is explicitly available from expanded groups (e.g., mapped_rows, store_totals).

### Workflow Steps
1. Load dictionary (if not already attached)
2. Index accounts (if account_index is missing)
3. Expand period first to unlock temporal context
4. Expand store for location context
5. Map lines using account_index
6. Aggregate to produce store_totals
7. Inspect outputs after each critical operation (e.g., map_lines produces mapped_rows, aggregate produces store_totals)
8. Publish only when deliverable is fully materialized and validated.

### Warnings
- Avoid redundant expansions unless explicitly required
- Only apply operations with clear prerequisites
- Do not perform exploratory steps when the correct tool is evident
- Skip expand_account/expand_period if account_expanded/period_expanded are already present
