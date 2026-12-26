

## Tool Dependencies and Void Conditions

| Tool              | Required Outputs                          | Void If Missing | Support Count |
|-------------------|-------------------------------------------|-----------------|---------------|
| expand_period     | [account_expanded]                        | Yes             | 4             |
| index_accounts    | [base_worksheet, dictionary_attached]     | Yes             | 4             |
| map_lines         | [source_rows, account_index, period_expanded] | Yes         | 4             |
| aggregate         | [mapped_rows]                             | Yes             | 4             |
| expand_account    | [dictionary_attached, account_index]      | Yes             | 4             |

## Output Dependency Chains

| Target Output      | Required Sequence                                                                 | Support Count |
|--------------------|-----------------------------------------------------------------------------------|---------------|
| mapped_rows        | expand_store → expand_account → index_accounts → expand_period → map_lines      | 4             |
| source_rows        | expand_store → expand_account → expand_period                                     | 4             |
| account_index      | index_accounts (direct)                                                           | 4             |
| store_totals       | map_lines (requires mapped_rows) → aggregate                                      | 4             |

## Execution Constraints

1. **Expansion Order**: Groups must be expanded in nested hierarchy: store → account → period (store_expanded required before account_expanded, etc.)
2. **Prohibited Operations**: When required_output is source_rows, map_lines is prohibited as it replaces source_rows with mapped_rows.
3. **Publish Rule**: Only executable when required_output is present in available_outputs.
4. **Resource Cost**: Processing tools (expand_*, map_lines, aggregate) consume 1 work unit each. Inspection/publish cost 0.
5. **Index Precondition**: index_accounts requires dictionary_attached in starting_stock.
6. **Map Lines Requirements**: Requires both account_index and source_rows.

## State Transitions and Constraints

- Applying **expand_period** without account_expanded sets operation status to candidate_void.
- Applying **map_lines** replaces source_rows → mapped_rows (deletes source_rows). This invalidates deliverables requiring source_rows.
- Applying **index_accounts** without dictionary_attached voids publication for account_index.
- **load_dictionary** must be excluded if dictionary_attached is present in starting_stock. Redundant use voids candidate and ends order.
