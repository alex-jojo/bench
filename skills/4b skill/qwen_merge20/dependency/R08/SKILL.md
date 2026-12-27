

```markdown
# Skill: Work Order Execution for Deliverables

## Application Procedure

1. **Load Dictionary**: If the deliverable requires `dictionary_attached`, call `load_dictionary`. This is essential for tasks requiring account dictionary alignment (e.g., `mapped_rows`, `store_totals`).
2. **Expand Groups**: Depending on the deliverable:
   - For **source_rows**: Expand `period`, `account`, and `store` groups in sequence.
   - For **mapped_rows**: Expand `account` and `store` groups, then apply `map_lines`.
   - For **store_totals**: Expand `store` group, apply `map_lines`, then `aggregate`.
   - For **store_expanded**: Expand `store` group.
3. **Map Lines**: If the deliverable is `mapped_rows`, apply `map_lines` after `load_dictionary` and group expansions.
4. **Aggregate**: If the deliverable is `store_totals`, apply `aggregate` after `map_lines`.
5. **Publish**: Only when the required output (e.g., `source_rows`, `mapped_rows`, `store_totals`, `store_expanded`) is explicitly present on the worksheet.

## Conditional Rules

- **Load Dictionary**: Required for deliverables dependent on `dictionary_attached`. Skipping this voids the candidate if the deliverable requires it.
- **Expand Groups**: 
  - `expand_period`, `expand_account`, and `expand_store` are required for deliverables involving period, account, or store context (e.g., `source_rows`, `store_expanded`).
  - Reapplying `expand_account`, `expand_period`, or `expand_store` voids the candidate.
- **Map Lines**: Required for `mapped_rows`. Must be called after `load_dictionary` and group expansions. Failure to have `source_rows` voids the candidate.
- **Aggregate**: Required for `store_totals`. Must be called after `map_lines`. Reapplying `aggregate` voids the candidate.
- **Publication**: Only allowed if the worksheet contains the required output (e.g., `source_rows`, `mapped_rows`, `store_totals`, `store_expanded`). Missing outputs void the candidate.

## Unresolved Cases

- **Order of Group Expansions**: The sequence of `expand_period`, `expand_account`, or `expand_store` may affect outcomes, but no consensus exists on optimal order.
- **Dictionary Dependency**: Whether `load_dictionary` is required for all deliverables or only specific ones (e.g., `mapped_rows`, `store_totals`).
- **Expand Store Failure**: The exact conditions under which `expand_store` fails (e.g., group exposure, missing prerequisites) remain unclear.
- **Source Rows Requirement**: For deliverables like `source_rows`, the worksheet must explicitly contain `source_rows` even if other outputs (e.g., `store_expanded`) are present.
- **Tool Reapplication**: Reusing `index_accounts` or `aggregate` voids the candidate, but the necessity of these tools for specific deliverables is unverified.

## Notes

- **Single-Use Processing**: Reapplying tools like `index_accounts`, `expand_account`, or `aggregate` voids the candidate, even if they were previously applied.
- **Prerequisite Checks**: Missing prerequisites (e.g., `source_rows` for `map_lines`) void the candidate, even if other steps are completed.
- **Publication Criteria**: Publication is only successful if the worksheet meets the deliverable’s exact output requirements, not just intermediate steps.

This skill synthesizes the common requirements and constraints from the instance, ensuring efficient and compliant work order execution.
```