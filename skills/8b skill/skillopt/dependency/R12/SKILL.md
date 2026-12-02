

## Prerequisite Check
Always use `inspect` to verify available_outputs before applying any processing tool. Confirm all required outputs are present before proceeding. If prerequisites are missing, prioritize operations that generate those outputs before dependent tools.

### Always inspect first
Begin every task with an inspect action to identify available outputs, remaining work units, and required operations. This ensures optimal resource allocation and avoids redundant steps.

## Required Output Completion
Only call `publish` when all required_outputs from the work_order are explicitly available in available_outputs.

### Expand missing groups
When required outputs like account_expanded/period_expanded/store_expanded are missing from starting_stock, use expand_account/expand_period/expand_store to unlock necessary processing steps.
