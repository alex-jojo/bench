

```markdown
# Task Execution Skill: Data Processing Workflow for Deliverable Generation

## Application Procedure
1. **Inspect** the worksheet to identify required deliverables and available outputs.
2. **Sequence Operations** based on dependencies:
   - For `account_expanded`: Apply `expand_account` directly if it's the sole required output.
   - For `period_expanded`: Apply `expand_period` after ensuring `account_index` is available (via `index_accounts` or `starting_stock`).
   - For `store_expanded`: Apply `expand_store` directly if it's the sole required output.
   - For `dictionary_attached`: Apply `load_dictionary` if not already present in `starting_stock`.
   - For `mapped_rows`: 
     - Ensure `source_rows` is available (via `expand_store` if missing).
     - Attach the dictionary (`load_dictionary`) if not already present.
     - Apply `map_lines` to generate `mapped_rows`.
   - For `store_totals`: 
     - Ensure `mapped_rows` is available (via `map_lines`).
     - Apply `aggregate` to produce `store_totals`.
3. **Publish** when the required deliverable is fully materialized (e.g., `mapped_rows`, `store_totals`, etc.).

## Conditional Rules
- **Prerequisite Checks**:
  - `index_accounts` requires `account_index` (generated via `index_accounts` or present in `starting_stock`).
  - `load_dictionary` must precede `map_lines` or `index_accounts` to avoid voiding the candidate.
  - `map_lines` requires `source_rows` (generated via `expand_store` if missing).
  - `aggregate` requires `mapped_rows` as input.
- **Single-Use Constraints**:
  - Reapplying a tool that has already been used (e.g., `expand_account` again) voids the candidate.
  - Applying a tool without its prerequisites (e.g., `map_lines` without `source_rows`) voids the candidate.
- **Output-Specific Actions**:
  - `account_expanded` → `expand_account` only.
  - `period_expanded` → `expand_period` after `account_index` is available.
  - `store_expanded` → `expand_store` only.
  - `dictionary_attached` → `load_dictionary` only.
  - `mapped_rows` → `expand_store` + `load_dictionary` + `map_lines` in sequence.
  - `store_totals` → `map_lines` + `aggregate` in sequence.

## Unresolved Cases
- **Interdependencies**:
  - Whether `expand_store` can be skipped for `source_rows` if `account_expanded` or `period_expanded` already provide it.
  - Whether `load_dictionary` is strictly required for `map_lines` if `account_index` is present.
- **Alternative Paths**:
  - Could `expand_account` or `expand_period` generate `source_rows` or `mapped_rows` under certain conditions?
  - Are there scenarios where `aggregate` could fulfill a `mapped_rows` deliverable (e.g., via implicit mapping)?
- **Precedence Conflicts**:
  - Trajectory R13 suggests `expand_store` might fail if applied after `expand_account` without additional prerequisites. No evidence confirms whether `expand_store` must precede `expand_account` or require `expand_period`.
  - Trajectory R11 shows `expand_period` may require `mapped_rows` or `source_rows` as prerequisites, but this is unconfirmed.

## Notes
- **Minimize Calls**: Always reuse existing outputs (e.g., `account_index` from `starting_stock`) to avoid redundant operations.
- **Work Units**: Prioritize steps that consume fewer work units (e.g., `inspect` and `publish` cost zero).
- **Validation**: If a deliverable is present but publication fails (e.g., R20), verify data completeness or format requirements (not explicitly tested in skills).
```