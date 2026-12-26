---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
### Expansion Requirements
- **period_expanded**: Check starting_stock. If absent, apply `expand_period`. Skip if present (R07/R07).
- **account_expanded**: Check starting_stock. If absent, apply `expand_account`. Skip if present (R07/R07).
- **store_expanded**: Check starting_stock. If absent, apply `expand_store`. Skip if present (R07/R07).
- **source_rows**: Required for `map_lines`. Generated via `expand_store` if not in starting_stock (R07/R15).

### Indexing and Mapping Dependencies
- **account_index**: Requires `dictionary_attached`. If not in starting_stock, apply `load_dictionary` first (R07/R12). Then apply `index_accounts` (R07/R04).
- **mapped_rows**: Requires `source_rows` (via `expand_store`) and `account_index` (via `index_accounts`). Apply `map_lines` after both are available (R07/R15, R07/R16).

### Aggregation and Publication
- **store_totals**: Requires `mapped_rows`. Apply `aggregate` after `map_lines` (R07/R17).
- **Publication**: Only succeeds if all target deliverables (e.g., `account_index`, `mapped_rows`, `store_totals`) are in `available_outputs` (R07/R09). Reject if any required output is missing (R07/R19).

### Rejected Operations
- **load_dictionary**: Void if `dictionary_attached` is already in starting_stock (R07/R14).
- **expand_account**: Void if prerequisites (e.g., `source_rows`, `mapped_rows`) are missing (R07/R11).
- **index_accounts**: Void if `dictionary_attached` is missing (R07/R12).
- **map_lines**: Void if `source_rows` or `account_index` are missing (R07/R15, R07/R16).
- **aggregate**: Void if `mapped_rows` are missing (R07/R17).

### Terminal Acceptance
- **Success**: When all deliverables are in `available_outputs` and `publish` is called (e.g., R07/R01, R07/R04).
- **Failure**: When any required output is unmet (e.g., R07/R19) or a void operation is applied (e.g., R07/R11, R07/R14).

### Starting Stock Considerations
- If starting_stock contains required expanded groups (e.g., `source_rows`), skip corresponding expansion steps (R07/R07).
- If starting_stock contains `dictionary_attached`, skip `load_dictionary` (R07/R14).
