

## Prerequisite Validation
Before using any tool, verify all required inputs are present in `available_outputs`. For example: load dictionary before using it, expand period before store, and ensure source_rows exists for map_lines. Delay tool execution if prerequisites are missing.

## Enforce Operation Order
Process in dependency order: load_dictionary → expand_account/expand_period/expand_store → index_accounts → map_lines → aggregate. Avoid out-of-order processing that voids candidates.

## Inspect Initial State
Always begin by using the inspect tool to check available outputs, remaining resources, and operations performed. This ensures awareness of the current worksheet state and prevents redundant or missing steps.

## Verify Outputs Before Publishing
Only publish when target output (e.g., store_totals or source_rows) is explicitly in `available_outputs` and worksheet meets deliverable specification.
