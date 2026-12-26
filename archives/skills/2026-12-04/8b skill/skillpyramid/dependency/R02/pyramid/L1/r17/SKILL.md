---
name: dependency-r02-r17
description: |
  Produce mapped_rows by applying map_lines after account_index and dictionary_attached are available, with optional expansion of groups if needed.
---

# Dependency-R02-R17: Map Lines to Mapped Rows

## Purpose
Generate the `mapped_rows` deliverable by applying the `map_lines` tool after ensuring `account_index` and `dictionary_attached` are available. Optionally expand a group if required by the deliverable.

## When to Use
- The target deliverable is `mapped_rows`.
- `account_index` (from `index_accounts`) and `dictionary_attached` (from `load_dictionary`) are already available.
- Optional expansion of a group (period, store, or account) is required for the deliverable.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- `account_index` (produced by `index_accounts`) and `dictionary_attached` (from `load_dictionary`).
- Optional: A specified group type (period, store, or account) to expand, if needed.

## Workflow
1. **Verify Prerequisites**: Confirm `account_index` and `dictionary_attached` are present in the worksheet.
2. **Execute Mapping**: Apply the `map_lines` tool to assign reporting lines to original postings, producing `mapped_rows`.
3. **Optional Expansion**: [reuse skill: expand-group-to-expanded-output | when: group expansion needed | provides: expanded group output] If the deliverable requires expanding a group (e.g., `period_expanded`, `store_expanded`, or `account_expanded`), invoke the `expand_*` tool for the specified group type.
4. **Publish**: Call `publish` to submit the worksheet as the deliverable once all required outputs are achieved.

## Verification
- Confirm `mapped_rows` is present after `map_lines` is applied.
- If expansion is required, verify the corresponding expanded output (`period_expanded`, `store_expanded`, or `account_expanded`) is available.
- Ensure `publish` is called successfully without voiding the candidate.

## Constraints / Guardrails
- **Prerequisite Dependency**: Requires `account_index` and `dictionary_attached` to be available before `map_lines` can execute.
- **No Group Expansion by Default**: Expansion of groups is optional and must be explicitly triggered if needed.
- **Irreversible Failure**: Missing prerequisites or incorrect tool usage (e.g., `aggregate`) will void the candidate.

## Output
The worksheet containing `mapped_rows` and any expanded group output (`period_expanded`, `store_expanded`, or `account_expanded`), published as the deliverable.
