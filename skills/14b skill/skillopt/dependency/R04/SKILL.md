

## Prerequisite Verification
Before any operation, inspect available_outputs to confirm:
1. Required inputs (e.g., dictionary_attached, account_index) are present
2. Target output hasn't been completed by prior steps
3. Sufficient work units remain
4. Operation dependencies are satisfied (e.g., map_lines requires account_index)

## Output-Tool Mapping
Always first identify the required output, then select the tool that produces it. For example:
- period_expanded → expand_period
- dictionary_attached → load_dictionary
- source_rows → map_lines

## Output Reuse Optimization
Reuse outputs from `starting_stock` (base_worksheet, account_index, dictionary_attached) and previously generated `available_outputs` to minimize processing calls and conserve work units.

## Operation Sequencing
Prioritize operations in the order: 1) Verify starting_stock contents 2) Perform missing expansions/mappings 3) Confirm required_output is present 4) Publish
