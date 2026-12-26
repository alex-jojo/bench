name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
1. Expand_store → expand_period → expand_account in sequence to generate required outputs
2. Load_dictionary must be applied before map_lines
3. map_lines must be applied before aggregate
4. Aggregate requires mapped_rows and store_totals
5. Publish only when store_expanded, period_expanded, account_expanded, dictionary_attached, and store_totals are all present
6. expand_account, index_accounts, account_expanded require dictionary_attached to be present
7. Check available_outputs before applying expansion tools
8. Validate source_rows availability before map_lines