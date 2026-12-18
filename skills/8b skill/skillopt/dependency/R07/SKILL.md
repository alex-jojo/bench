

## Dependencies
- **load_dictionary**: Requires `base_worksheet` (from starting_stock) and absence of `dictionary_attached`. Produces `dictionary_attached`.
- **expand_account**: Requires `base_worksheet` (from starting_stock) and absence of `account_expanded`. Produces `account_expanded`.
- **expand_store**: Requires `base_worksheet` (from starting_stock) and absence of `store_expanded`. Produces `store_expanded`.
- **map_lines**: Requires `dictionary_attached` (from load_dictionary) and `account_index` (from index_accounts). Produces `mapped_rows`.
- **aggregate**: Requires `mapped_rows` (from map_lines) and `store_expanded` (from starting_stock or expand_store). Produces `store_totals`.

## map_lines Prerequisites
When `source_rows` and `account_index` are present, execute `map_lines` to produce `mapped_rows`. Otherwise, this operation voids the candidate.

```
if source_rows exists and account_index exists:
  perform map_lines
else:
  candidate_void
```

Ordered decisions: If required_output is 'store_expanded', then 'expand_store' must be called before 'publish'.

Dependencies: To produce 'account_index', 'index_accounts' must be called before 'publish'.
