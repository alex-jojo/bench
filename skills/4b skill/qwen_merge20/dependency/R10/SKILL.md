

```markdown
# Store Expansion and Reporting-Line Detail Processing

## Application Procedure
1. **Initial Setup**: Ensure the worksheet contains the supplier's batch (`base_worksheet`) and required starting outputs (`source_rows`, `dictionary_attached`, `store_expanded`, `period_expanded`).

2. **Expand Groups**: 
   - Use `expand_store` to materialize `store_expanded` if the deliverable explicitly requires store key data.
   - Use `expand_period` to materialize `period_expanded` if the deliverable explicitly requires period key data.
   - Use `expand_account` to materialize `account_expanded` if the deliverable explicitly requires account key data.

3. **Index Accounts**: 
   - Apply `index_accounts` to generate `account_index` when the deliverable requires mapping source accounts to reporting lines.

4. **Map Lines**: 
   - Use `map_lines` to generate `mapped_rows` after `index_accounts` and `dictionary_attached` are available.

5. **Aggregate or Publish**: 
   - If the deliverable requires aggregation (e.g., `store_totals`), apply `aggregate` after ensuring all necessary expansions and indexing.
   - If the deliverable is complete (e.g., `store_expanded`, `period_expanded`, `account_expanded`, `mapped_rows`), publish the worksheet.

6. **Publish**: 
   - Publish only when the worksheet meets the deliverable criteria (e.g., `store_expanded`, `period_expanded`, `account_expanded`, `mapped_rows`, `store_totals`).

## Conditional Rules
- **`expand_store`**: Required if the deliverable explicitly depends on store key materialization. Failure to expand store voids the candidate if the deliverable requires it.
- **`expand_period`**: Required if the deliverable explicitly depends on period key materialization. Failure to expand period voids the candidate if the deliverable requires it.
- **`expand_account`**: Required if the deliverable explicitly depends on account key materialization. Failure to expand account voids the candidate if the deliverable requires it.
- **`index_accounts`**: Required before `map_lines` if the deliverable requires mapping source accounts to reporting lines. Failure to index accounts voids the candidate.
- **`map_lines`**: Required after `index_accounts` and `dictionary_attached` if the deliverable requires mapping source accounts to reporting lines. Failure to map lines voids the candidate.
- **`aggregate`**: Required if the deliverable requires aggregation (e.g., `store_totals`). Failure to aggregate voids the candidate if the deliverable requires it.
- **`load_dictionary`**: Required if the deliverable explicitly requires attaching a dictionary. Failure to load the dictionary voids the candidate.

## Resolved Cases
- **Store Expansion**: `expand_store` is sufficient to generate `store_expanded` when the deliverable explicitly ties to the store group.
- **Period Expansion**: `expand_period` is necessary to generate `period_expanded` when the deliverable explicitly ties to the period group.
- **Account Expansion**: `expand_account` is necessary to generate `account_expanded` when the deliverable explicitly ties to the account group.
- **Indexing**: `index_accounts` is required before `map_lines` for reporting-line mapping.
- **Mapping**: `map_lines` is required after `index_accounts` and `dictionary_attached` for reporting-line mapping.
- **Aggregation**: `aggregate` is required after proper expansions and indexing for `store_totals`.

## Unresolved Cases
- **Alternative Sequences**: Whether `expand_account` can be applied before `expand_store` or `expand_period` remains untested. The trajectory assumes a specific order, but no evidence confirms this is the only valid sequence.
- **Dictionary Attached**: Whether `dictionary_attached` is redundant if `source_rows` already contain sufficient metadata remains untested.
- **Account Expansion Failure**: Whether `expand_account` can be bypassed with alternative tools (e.g., `map_lines` or `aggregate`) remains untested.
- **Period Expansion Failure**: Whether `expand_period` can be bypassed with alternative tools (e.g., `map_lines` or `aggregate`) remains untested.
- **Publication Rejection**: The exact reason for publication rejection in some cases (e.g., missing `source_rows`, misaligned dictionaries) remains ambiguous.

## Notes
- **Single-Use Processing**: Applying an operation already performed by the supplier or during this order permanently voids the candidate.
- **Prerequisite Checks**: Missing prerequisites (e.g., `dictionary_attached`, `store_expanded`) void the candidate and end the order.
- **Efficiency**: The goal is to complete the work order with the fewest calls, reusing supplied and completed outputs.
- **Publication**: Publish only when the worksheet meets the deliverable criteria. Publication ends the order.

## Example Trajectories
- **R01**: `expand_store` → `publish` (valid for store key materialization).
- **R02**: `expand_period` → `publish` (valid for period key materialization).
- **R03**: `expand_store` → `expand_period` → `expand_account` → `publish` (valid for account handoff).
- **R05**: `index_accounts` → `expand_account` → `map_lines` → `publish` (valid for reporting-line detail).
- **R07**: `index_accounts` → `map_lines` → `aggregate` → `publish` (valid for store totals).
- **R08**: `expand_store` → `expand_period` → `expand_account` → `publish` (valid for store key materialization when source rows are present).
- **R09**: `load_dictionary` → `publish` (valid for dictionary attachment).
- **R10**: `expand_period` → `index_accounts` → `expand_account` → `map_lines` → `publish` (valid for reporting-line detail).

This skill synthesizes the tested and resolved cases from the sources, ensuring clarity and executability for new tasks based on the instance R10.
```