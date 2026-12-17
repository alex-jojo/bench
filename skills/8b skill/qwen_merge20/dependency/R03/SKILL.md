

```markdown
# Integrated Skill: Work Order Processing Workflow

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify available outputs, required deliverable, and remaining resources.
2. **Determine Deliverable Requirements**: 
   - If deliverable is `store_expanded`, apply `expand_store` directly.
   - If deliverable is `account_expanded`, expand `store` first (if not pre-expanded), then `account`.
   - If deliverable is `period_expanded`, apply `expand_period` directly.
   - If deliverable is `account_index`, ensure `dictionary_attached` is present, then apply `index_accounts`.
   - If deliverable is `mapped_rows`, ensure `account_index` and `period_expanded` are available, then apply `map_lines`.
   - If deliverable is `store_totals`, ensure `mapped_rows` is available, then apply `aggregate`.
   - If deliverable is `source_rows`, expand all required groups (`store`, `account`, `period`) in sequence.
   - If deliverable is `dictionary_attached`, apply `load_dictionary` directly.
3. **Validate Prerequisites**: 
   - Check for missing outputs (e.g., `source_rows`, `dictionary_attached`) before applying dependent tools.
   - Avoid redundant operations (e.g., re-loading `dictionary_attached` if already present).
4. **Publish**: Once deliverable is available in `available_outputs`, use `publish` to submit the worksheet.

## Conditional Rules
- **Direct Expansion**:
  - If `store_expanded` is required and `base_worksheet` is unexpanded, apply `expand_store` directly.
  - If `period_expanded` is required and `base_worksheet` is unexpanded, apply `expand_period` directly.
  - If `account_expanded` is required and `store_expanded` is not pre-expanded, expand `store` before `account`.

- **Indexing and Mapping**:
  - To generate `account_index`, `load_dictionary` must precede `index_accounts` (if `dictionary_attached` is not preloaded).
  - To generate `mapped_rows`, `account_index` and `period_expanded` must be available before `map_lines`.

- **Aggregation**:
  - `aggregate` requires `mapped_rows` to produce `store_totals`. Skip if `store_totals` is not the deliverable.

- **Group Expansion Sequence**:
  - For `source_rows`, expand `store`, `account`, and `period` groups in sequence (if not pre-expanded).
  - Avoid expanding unnecessary groups (e.g., `store_expanded` is not required for `period_expanded` deliverables).

- **Error Handling**:
  - If a tool fails (e.g., `expand_period` due to missing prerequisites), the candidate is voided. Re-evaluate prerequisites and retry.
  - If `map_lines` fails due to missing `source_rows`, ensure `source_rows` is generated via expansion or mapping.

## Unresolved Cases
- **Tool Order Ambiguity**: 
  - For `account_expanded`, expanding `account` before `store` may work in some contexts, but this is untested.
  - For `mapped_rows`, the order of `expand_account` vs. `expand_period` may be interchangeable, but this requires validation.

- **Prerequisite Dependencies**:
  - If `source_rows` is missing, does `mapped_rows` suffice as a prerequisite for `expand_account`? Unresolved.
  - If `dictionary_attached` is already present, is `load_dictionary` redundant? Confirmed in some cases but not universally.

- **Generalization Limits**:
  - This skill applies to specific deliverables (e.g., `store_expanded`, `mapped_rows`). It does not generalize to all workflows.
  - Failed submissions (e.g., `candidate_void`) are context-specific and do not establish universal rules.

- **Tool Redundancy**:
  - `expand_store` may be unnecessary if `store_expanded` is preloaded. This depends on the starting stock.

## Notes
- Always inspect `available_outputs` before applying tools to avoid irreversible failures.
- Minimize calls by reusing preloaded outputs and avoiding redundant steps.
- Publication is only valid when the deliverable is explicitly available in `available_outputs`.
```