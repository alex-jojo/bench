

```markdown
# Skill: Work Order Processing with Conditional Tool Application

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and prerequisites.
2. **Apply tools** in dependency order to achieve the required deliverable:
   - **`load_dictionary`** must be called first to attach the account dictionary (`dictionary_attached`) if needed.
   - **`index_accounts`** requires `dictionary_attached` and produces `account_index`.
   - **`expand_account`, `expand_period`, `expand_store`** produce `account_expanded`, `period_expanded`, `store_expanded` respectively.
   - **`map_lines`** requires `account_index` and `store_expanded` (or `period_expanded`) to generate `mapped_rows`.
   - **`aggregate`** requires `mapped_rows` to produce `store_totals`.
   - **`publish`** is triggered only when the required output (e.g., `account_expanded`, `period_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, or `source_rows`) is present.
3. **Avoid overwriting** `source_rows` by not applying `map_lines` if the deliverable requires raw postings.

## Conditional Rules
- **`expand_account`**: Apply if the deliverable requires `account_expanded` (e.g., R01, R04). No other tool produces this output directly.
- **`expand_period`**: Apply if the deliverable requires `period_expanded` (e.g., R02). No other tool produces this output directly.
- **`expand_store`**: Apply if the deliverable requires `store_expanded` (e.g., R03, R18). No other tool produces this output directly.
- **`index_accounts`**: Apply if the deliverable requires `account_index` (e.g., R04, R05, R06). Requires `dictionary_attached`.
- **`map_lines`**: Apply if the deliverable requires `mapped_rows` (e.g., R05, R06, R10). Requires `account_index` and `store_expanded` (or `period_expanded`).
- **`aggregate`**: Apply if the deliverable requires `store_totals` (e.g., R07, R08, R16). Requires `mapped_rows`.
- **`load_dictionary`**: Apply exactly once to attach the dictionary (`dictionary_attached`). Reapplication voids the candidate.
- **`publish`**: Trigger only when the required output is present (e.g., `account_expanded`, `period_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, or `source_rows`).

## Unresolved Cases
- **`source_rows` preservation**: The skill explicitly requires `source_rows` to be present before publication. While `map_lines` can overwrite it, the deliverable may require raw postings, so `map_lines` should not be used in such cases.
- **`store_expanded` dependency**: While `expand_store` is required to produce `store_expanded`, the trajectory in R18 shows that `store_expanded` may be pre-existing in the starting stock, making `expand_store` optional.
- **`dictionary_attached` necessity**: `index_accounts` requires `dictionary_attached`, but if the supplier's batch already contains the dictionary (as in R04), it may not need to be explicitly loaded.
- **`map_lines` vs. `aggregate`**: `map_lines` is incompatible with deliverables requiring `store_totals` (e.g., R16), but `aggregate` is required for `store_totals`.
- **`expand_account` vs. `index_accounts`**: While `expand_account` produces `account_expanded`, `index_accounts` produces `account_index`. Both may be needed depending on the deliverable, but `index_accounts` is often sufficient for mapping.

## Key Constraints
- **Single-use processing**: Applying a tool already performed by the supplier or during this order voids the candidate.
- **Prerequisite checks**: Missing prerequisites (e.g., `dictionary_attached`, `store_expanded`) void the candidate.
- **Minimum calls**: Complete the work order with the fewest calls (e.g., R04 uses `index_accounts` alone, R02 uses `expand_period` alone).
- **Publication**: Only publish when the worksheet meets the requested deliverable.

## Notes
- **Failed submissions** are evidence against the outcome for the observed case (e.g., R11, R12, R15).
- **Generalize** details specific to one episode (e.g., `dictionary_attached` is required for `index_accounts` in most cases, but may be preloaded in some scenarios).
```