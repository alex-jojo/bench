

## ALWAYS INSPECT FIRST
Check available_outputs and remaining_calls before performing any operations.

## FOLLOW DEPENDENCY CHAINS
Execute tools in prerequisite order (e.g., dictionary -> index_accounts -> map_lines) to ensure required outputs are available.

Use the tool that produces the required output. For example, if the required output is 'store_totals', use 'aggregate'; if it's 'mapped_rows', use 'map_lines'.

## Expand Groups First
Always expand required groups (expand_store, expand_period, expand_account) in the order they appear in the listed_tool_order to satisfy prerequisites for downstream operations.
