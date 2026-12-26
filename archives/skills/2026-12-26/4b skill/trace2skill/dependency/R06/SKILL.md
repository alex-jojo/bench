---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify exposed groups and attached dictionaries before applying expand operations. Check the listed_tool_order for valid sequences. Ensure "period_expanded" is generated before publishing.

### Prioritize Required Outputs
Identify the target output (e.g., `period_expanded`, `store_totals`) first. Focus on required operations rather than exploratory steps. Skip unnecessary inspections unless explicitly needed.

### Sequence Operations Correctly
Perform operations in the order they appear in the task description. For example: index_accounts → expand_account → expand_period → expand_store → map_lines → publish. Avoid reversing or skipping critical steps.

### Reuse Available Resources
Leverage pre-existing outputs like `base_worksheet` and `dictionary_attached`. Avoid redundant calls by reusing completed outputs and supplier batches.

Follow the sequence: expand_account → expand_period → expand_store to ensure intermediate outputs are available. Apply only the operations required to produce the target output. Publish immediately when the worksheet meets the deliverable.

## Tool Order
Follow the listed_tool_order strictly: load_dictionary → index_accounts → expand_account → expand_period → expand_store → map_lines → aggregate → publish.

## Prerequisites
Always verify required inputs before tool execution. index_accounts requires dictionary_attached and mapped_rows. map_lines must precede index_accounts.

## Output Inspection
Inspect available_outputs after each expansion (period/store) and before using tools that depend on mapped_rows or store_expanded.

## Key Steps
1. Verify all required outputs (e.g. source_rows) are available in available_outputs before calling map_lines
2. Expand account/period/store groups before mapping/aggregate operations
3. Reserve map_lines until source_rows and store_expanded are confirmed
4. Validate store_totals exists before publishing

## Validation Checkpoints
- Check available_outputs for required inputs before each tool call
- Ensure group expansions (account_expanded, period_expanded) are completed before mapping
- Confirm store_totals is populated before publishing
