

# Skill: Task Execution for Data Processing Workflows

## Application Procedure

1. **Inspect the worksheet** to identify available outputs, remaining work units, and prerequisites.
2. **Determine the deliverable** required (e.g., `store_expanded`, `mapped_rows`, `store_totals`, etc.).
3. **Execute operations in the correct sequence** based on the deliverable and prerequisites:
   - For `store_expanded`: Apply `expand_store` directly (no prerequisites).
   - For `period_expanded`: Confirm prerequisites with `inspect`, then apply `expand_period`.
   - For `account_expanded`: Apply `expand_account` directly (no prerequisites).
   - For `account_index`: Apply `load_dictionary` (if `dictionary_attached` is missing), then `index_accounts`.
   - For `mapped_rows`: Apply `load_dictionary` (if needed), then `index_accounts`, `expand_account`, and `map_lines`.
   - For `store_totals`: Apply `index_accounts`, `map_lines`, then `aggregate`.
   - For `source_rows`: Apply `expand_account` (prerequisite for `map_lines`).
   - For `dictionary_attached`: Apply `load_dictionary` only after `account_index` is available.
4. **Publish** immediately when the required deliverable is present in `available_outputs`.

---

## Conditional Rules

### Deliverable-Specific Sequences

| Deliverable         | Required Steps                                                                 | Prerequisites                                                                 |
|---------------------|----------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| `store_expanded`    | `expand_store`                                                                  | None (base worksheet may already contain `store_expanded`—inspect first)      |
| `period_expanded`   | `inspect` → `expand_period`                                                     | Ensure `expand_period` is not already in `available_outputs`                  |
| `account_expanded`  | `expand_account`                                                                | None (base worksheet may already contain `account_expanded`—inspect first)    |
| `account_index`     | `load_dictionary` (if `dictionary_attached` is missing) → `index_accounts`      | `dictionary_attached` must be attached before `index_accounts`                |
| `mapped_rows`       | `load_dictionary` (if needed) → `index_accounts` → `expand_account` → `map_lines` | `source_rows` (from `expand_account`), `account_index` (from `index_accounts`) |
| `store_totals`      | `index_accounts` → `map_lines` → `aggregate`                                    | `mapped_rows` (from `map_lines`)                                              |
| `source_rows`       | `expand_account`                                                                | None (base worksheet may already contain `source_rows`—inspect first)         |

### Prerequisite Validation

- **`map_lines`** requires `source_rows` (from `expand_account`) and `account_index` (from `index_accounts`).
- **`aggregate`** requires `mapped_rows` (from `map_lines`).
- **`index_accounts`** requires `dictionary_attached` (from `load_dictionary`) to be present in `starting_stock` or applied first.
- **`load_dictionary`** requires `account_index` to be present (from `index_accounts`) in `available_outputs` to succeed.
- **`expand_account`** requires `account_index` to be present (from `index_accounts`) in `available_outputs` to succeed.

---

## Unresolved Cases

1. **Can `expand_store` or `expand_period` be skipped if their outputs are already in `starting_stock`?**  
   - Not confirmed. Trajectories show `expand_store` and `expand_period` were applied even when outputs were not explicitly required, but their omission may be valid in some cases.

2. **Is `load_dictionary` required for all `index_accounts` operations?**  
   - Evidence rules out `index_accounts` without `dictionary_attached`, but it is unclear if pre-attached dictionaries (in `starting_stock`) bypass this requirement.

3. **Can `expand_account` generate `source_rows` without `account_index`?**  
   - Trajectories suggest `expand_account` requires `account_index` (from `index_accounts`), but this is untested in cases where `dictionary_attached` is already present.

4. **Can `map_lines` succeed without `index_accounts`?**  
   - Trajectory R16 shows `map_lines` fails without `index_accounts`, but alternative paths (e.g., pre-indexed accounts) are untested.

5. **Is `inspect` redundant if prerequisites are explicitly checked?**  
   - Trajectories show redundant `inspect` calls, but skipping them may risk applying operations with missing prerequisites (which void the candidate).

---

## Key Constraints

- **Single-use processing**: Applying an operation that has already been performed (by the supplier or in this order) voids the candidate and ends the order.
- **Work unit limits**: Actions cost work units; publication and inspection cost zero. If no work units remain, processing attempts have no effect.
- **Output reuse**: Always check `available_outputs` for existing deliverables before applying new operations.