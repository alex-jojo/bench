---
name: dependency-r04-r06
description: |
  Provisional Skill: **Indexing and Mapping for Reporting-Line Assignment**
---

# Indexing and Mapping for Reporting-Line Assignment

## Purpose
Assign reporting lines to source postings by indexing accounts and loading dictionaries, with optional reuse of group-expansion capabilities.

## When to Use
When the required output is `mapped_rows` and the worksheet contains `source_rows` (as in trajectory R06), this sequence ensures prerequisites for reporting-line assignment are met.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present in the worksheet.
- The target output `mapped_rows` is explicitly requested.
- No prerequisites like `account_expanded` or `store_expanded` are required for this deliverable.

## Workflow
1. **Index accounts** using `index_accounts` to link source accounts to supplier keys.
2. **Load the account dictionary** with `load_dictionary` to attach necessary reference data.
3. **Map lines** using `map_lines` to assign reporting lines to source postings.
4. **Publish** when `mapped_rows` is validated as the terminal success condition.
   - [reuse skill: expand-group-for-output-materialization | when: deliverable explicitly targets `store_expanded`, `account_expanded`, or `period_expanded` | provides: direct group expansion for standalone deliverables]

## Verification
- Confirm `mapped_rows` is present in `available_outputs` and no unmet dependencies exist.
- If deliverable requires `store_expanded`, `account_expanded`, or `period_expanded`, verify the shared group-expansion skill is applied before publication.

## Constraints / Guardrails
- This sequence is void if deliverable requires further processing like aggregation or mapping beyond `mapped_rows`.
- The shared group-expansion skill is not applicable here but may be reused for deliverables targeting expanded groups.

## Output
`mapped_rows` (reporting-line detail) validated as the terminal success condition.
