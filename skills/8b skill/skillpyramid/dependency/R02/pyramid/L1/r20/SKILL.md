---
name: dependency-r02-r20
description: |
  Provisional Skill: **Mapping and Aggregation with Group Expansion Reuse**
---

# Provisional Skill: **Mapping and Aggregation with Group Expansion Reuse**

## Purpose
Generate source_rows through mapping and aggregation while reusing a standardized group expansion operation for store or account groups.

## When to Use
- The deliverable requires `source_rows` (original postings) and store-level aggregation.
- The worksheet contains the supplier's base batch (`starting_stock`).
- Group expansion (store or account) is needed but no full group expansion deliverable is required.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- A specified group type (store or account) to expand.
- Sufficient work units to execute `index_accounts`, `map_lines`, `aggregate`, and `publish`.

## Workflow
1. **Index Accounts**: Call `index_accounts` to create the batch index linking source accounts to supplier records.
2. **Expand Group**: [reuse skill: expand-group-to-expanded-output | when: store or account group needed | provides: expanded group output] to open the required group (store or account) and generate `store_expanded` or `account_expanded`.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`. This step is critical for downstream aggregation.
4. **Aggregate Totals**: Apply `aggregate` to compute totals grouped by store (`store_totals`), which is a required output for the deliverable.
5. **Publish**: Ensure `source_rows` (original postings) are available before calling `publish` to submit the worksheet as the deliverable.

## Verification
- Confirm `mapped_rows` and `store_totals` are present after `map_lines` and `aggregate` are applied.
- Ensure `publish` is called successfully without voiding the candidate.

## Constraints / Guardrails
- **Single Group Expansion**: Only store or account groups may be expanded via the reused skill. Period groups are outside this skill's scope.
- **No Preprocessing**: This skill assumes the base worksheet is preloaded and no additional steps (e.g., `load_dictionary`) are required.
- **Irreversible Failure**: If the specified group is missing or the expansion fails, the candidate is voided, and the task ends.

## Output
The worksheet containing `mapped_rows`, `store_totals`, and `source_rows`, with the deliverable published as-is.
