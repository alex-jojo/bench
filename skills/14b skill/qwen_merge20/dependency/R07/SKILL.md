

```markdown
# Unified Skill: Task Execution for Deliverable Completion

## Application Procedure

1. **Inspect** the worksheet to identify required deliverables and available outputs.
2. **Validate prerequisites** for each operation based on the deliverable:
   - **For `period_expanded`**: Use `expand_period` directly (no other steps required).
   - **For `account_expanded`**: Use `expand_account` directly (no other steps required).
   - **For `store_expanded`**: Use `expand_store` directly (no other steps required).
   - **For `dictionary_attached`**: Use `load_dictionary` directly (no other steps required).
   - **For `account_index`**: 
     - Ensure `dictionary_attached` is present (via `load_dictionary`).
     - Apply `index_accounts` to generate `account_index`.
   - **For `mapped_rows`**: 
     - Ensure `dictionary_attached` is present (via `load_dictionary`).
     - Apply `index_accounts` to generate `account_index`.
     - Ensure `source_rows` is available (via `expand_store`).
     - Apply `map_lines` to generate `mapped_rows`.
   - **For `store_totals`**: 
     - Follow the sequence: `index_accounts` → `map_lines` → `aggregate` (requires `mapped_rows`).
3. **Publish** when the worksheet meets the requested deliverable.

---

## Conditional Rules

- **Prerequisite Validation**:
  - `index_accounts` requires `dictionary_attached` (apply `load_dictionary` first).
  - `map_lines` requires `source_rows` (generate via `expand_store`).
  - `aggregate` requires `mapped_rows` (generate via `map_lines`).
  - `expand_store` may require prior expansions (`expand_account`, `expand_period`) if `source_rows` is missing.

- **Order of Operations**:
  - For `mapped_rows`: `load_dictionary` → `index_accounts` → `expand_store` → `map_lines`.
  - For `store_totals`: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`.

- **Redundancy Avoidance**:
  - Skip expansions (`expand_account`, `expand_period`) unless the deliverable explicitly requires their outputs.
  - Avoid redundant `inspect` calls if the required output is already confirmed.

---

## Unresolved Cases

- **Dependency Ambiguity**:
  - Whether `expand_period` or `expand_account` is strictly required for `source_rows` (e.g., `expand_store` might depend on them, but this is untested).
  - Whether `account_expanded` (from starting_stock) can replace `index_accounts` for `mapped_rows` (untested).

- **Alternative Paths**:
  - Whether `expand_store` can be skipped if `source_rows` is already present (untested).
  - Whether `map_lines` can be applied without `index_accounts` if `account_index` is preloaded (untested).

- **Conflict Resolution**:
  - If `expand_store` fails due to missing prerequisites, test whether `expand_account` or `map_lines` can fulfill hidden dependencies (untested).

---

## Output Requirements

- **Publication** is valid only when the deliverable output is fully generated (e.g., `mapped_rows`, `store_totals`, `account_index`).
- **Work units** are consumed by processing steps (`expand`, `index`, `map`, `aggregate`). `inspect` and `publish` cost zero.
- **Failed submissions** indicate missing prerequisites (e.g., missing `source_rows` for `map_lines`).

---

## Notes

- **Single-use processing**: Applying an operation twice (e.g., `expand_store` after it has been used) voids the candidate.
- **Starting_stock**: Assume outputs listed in `starting_stock` are available unless explicitly missing (e.g., `source_rows` in R15).
- **Efficiency**: Minimize calls by reusing existing outputs (e.g., `dictionary_attached` in R04).
```