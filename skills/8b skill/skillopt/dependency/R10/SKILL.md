

## Prerequisite Rules
- expand_account requires account_index
- expand_period requires store_expanded
- index_accounts requires mapped_rows
- map_lines requires account_index and account_expanded

## Rule: Reporting Line Mapping
When `mapped_rows` is missing and `account_index` exists, perform `map_lines` after `load_dictionary` and `index_accounts` to produce `mapped_rows`.

## Output Protection
- source_rows must not be modified after initial availability
- publish requires exact required_output match

## Rule: Store Totals Aggregation
When `store_totals` is missing and `mapped_rows` exists, perform `aggregate` after `map_lines` to produce `store_totals`.
