

# Markdown Skill: Task Execution for Worksheet Deliverables

## Application Procedure
1. **Inspect** the worksheet to determine available outputs and required deliverables.
2. **Check prerequisites**: If `dictionary_attached` is needed, call `load_dictionary` first.
3. **Expand groups** if required outputs (e.g., `account_expanded`, `store_expanded`, `period_expanded`) are missing.
4. **Map lines** if `mapped_rows` is required, ensuring `dictionary_attached` and `source_rows` are present.
5. **Aggregate** if `store_totals` is needed, requiring `mapped_rows` and `store_expanded`.
6. **Publish** only when the worksheet meets the deliverable, confirming all required outputs are available.

## Conditional Rules
- **If target is `account_expanded`** and `base_worksheet` is present:
  - Call `expand_account` directly. Publication is valid immediately.
- **If target is `store_expanded`** and `base_worksheet` is present:
  - Call `expand_store` directly. Publication is valid immediately.
- **If target is `period_expanded`** and `base_worksheet` is present:
  - Call `expand_period` directly. Publication is valid immediately.
- **If target is `dictionary_attached`** and `account_index` is in `starting_stock`:
  - Call `load_dictionary` immediately. Confirm via `inspect` before publishing.
- **If target is `mapped_rows`**:
  - Ensure `dictionary_attached` is present. If not, call `load_dictionary`.
  - If `source_rows` is missing, expand `period` (or other groups as needed).
  - Call `map_lines` to generate `mapped_rows`. Publish if deliverable is met.
- **If target is `store_totals`**:
  - Ensure `mapped_rows` and `store_expanded` are present.
  - Call `aggregate` to generate `store_totals`. Publish upon completion.
- **If target is `source_rows`**:
  - Expand `account`, `store`, and `period` groups in any order. Publication is valid after all expansions.

## Resolved Conflicts
- **`expand_account` vs. `map_lines`**: `expand_account` alone satisfies `account_expanded` deliverables. `map_lines` is required only for `mapped_rows`.
- **`load_dictionary` vs. `index_accounts`**: `load_dictionary` is sufficient for `dictionary_attached` if `account_index` is present. `index_accounts` is required only if `account_index` is missing.
- **`expand_period` vs. `source_rows`**: `expand_period` generates `period_expanded`, but `source_rows` may require additional steps (unresolved).

## Unresolved Cases
1. **`store_expanded` prerequisites**: Whether `account_expanded` or `period_expanded` are required for `store_expanded` remains untested.
2. **`map_lines` failures**: If `source_rows` is missing, could alternative expansions (e.g., `account_expanded`) suffice? Uncertain.
3. **`aggregate` dependencies**: Does `store_totals` require `mapped_rows` or `store_expanded` alone? Evidence is inconclusive.
4. **Publication triggers**: If `source_rows` is observed but not explicitly generated, does it meet deliverable requirements? Ambiguous.

## Exceptions & Precedence
- **Redundant steps**: If `account_expanded` is already in `starting_stock`, skip `expand_account`.
- **Voided candidates**: Applying an operation with missing prerequisites (e.g., `map_lines` without `source_rows`) permanently voids the worksheet.
- **Work unit limits**: If no work units remain, processing attempts have no effect, but inspection and publication are unaffected.

## Output Requirements
- **Publication** must occur only when the worksheet contains the exact deliverable (e.g., `store_totals`, `mapped_rows`).
- **Inspection** is mandatory before critical steps (e.g., `map_lines`, `aggregate`) to confirm prerequisites.
- **Minimal calls**: Prioritize steps that generate required outputs without redundant expansions or tool calls.