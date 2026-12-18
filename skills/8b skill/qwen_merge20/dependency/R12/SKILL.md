

```markdown
# Skill: Comprehensive Work Order Processing for Deliverables

## Application Procedure
1. **Identify Target Deliverable**: Determine the required output from the work order (e.g., `account_expanded`, `store_totals`, `mapped_rows`, etc.).
2. **Check Starting Stock**: Confirm available outputs via `inspect` to avoid redundant steps.
3. **Conditional Execution**:
   - **Direct Expansion**: If the target is `account_expanded`, `store_expanded`, or `period_expanded`, apply `expand_account`, `expand_store`, or `expand_period` respectively. These steps directly produce the deliverable and allow immediate publication.
   - **Dictionary Attachment**: If `dictionary_attached` is required, call `load_dictionary` first. This is mandatory for `map_lines` or `store_totals` workflows.
   - **Mapping Lines**: For `mapped_rows`, ensure `dictionary_attached` and `source_rows` (via `expand_period`, `expand_store`, or `expand_account`) are available. Apply `map_lines` to generate `mapped_rows`.
   - **Aggregation**: For `store_totals`, confirm `mapped_rows` and `store_expanded` are present. Use `aggregate` to produce the deliverable.
4. **Publish**: Once the deliverable is confirmed via `inspect`, call `publish` to submit the worksheet. Publication ends the order.

## Conditional Rules
- **Direct Expansion**:
  - If target is `account_expanded` and `base_worksheet` is available, call `expand_account` → `publish`.
  - If target is `store_expanded` and `base_worksheet` is available, call `expand_store` → `publish`.
  - If target is `period_expanded` and `base_worksheet` is available, call `expand_period` → `publish`.
- **Dictionary Dependency**:
  - If `dictionary_attached` is required, call `load_dictionary` before any mapping or aggregation steps.
  - If `map_lines` is needed, ensure `dictionary_attached` and `source_rows` (from expansions) are present.
- **Mapping Workflow**:
  - If target is `mapped_rows`, sequence: `load_dictionary` → `expand_period`/`expand_store` → `map_lines` → `publish`.
- **Aggregation Workflow**:
  - If target is `store_totals`, sequence: `load_dictionary` → `expand_period`/`expand_store` → `map_lines` → `aggregate` → `publish`.
- **Publication**: Always verify via `inspect` that the deliverable is available before calling `publish`.

## Unresolved Cases
1. **Group Expansion Dependencies**:
   - Expanding multiple groups (e.g., `account_expanded`, `period_expanded`) may be required for `source_rows`, but this is untested for all scenarios.
   - The necessity of `expand_account` for `store_expanded` (R11) remains unresolved.
2. **Prerequisite Conflicts**:
   - If `account_index` is already present, skipping `index_accounts` is valid (R14), but this is context-dependent.
   - The failure of `map_lines` (R15) without `source_rows` confirms prerequisites are critical, but alternative pathways (e.g., untested tools) may exist.
3. **Tool Ordering Ambiguity**:
   - The order of `expand_period` and `expand_store` for `source_rows` is flexible (R08), but this does not generalize to all deliverables.
   - The sequence of `load_dictionary` and `map_lines` is mandatory (R16), but exceptions may exist if the dictionary is pre-attached.
4. **Publication Edge Cases**:
   - Missing `dictionary_attached` (R19) or `source_rows` (R20) directly invalidates publication, but other untested prerequisites (e.g., `mapped_rows`) could also cause failure.

## Notes
- **Optimization**: Avoid redundant steps (e.g., expanding groups unnecessarily) to minimize calls.
- **Failure Handling**: A failed submission (e.g., `candidate_void`) indicates a prerequisite is missing, not a universal rule.
- **Generalization**: Rules apply only to the observed cases; other workflows may require additional steps.
```