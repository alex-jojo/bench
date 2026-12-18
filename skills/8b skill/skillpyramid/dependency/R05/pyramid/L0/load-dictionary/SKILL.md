---
name: load-dictionary
description: |
  Attach the account dictionary to the workbook, a prerequisite for subsequent processing steps like mapping and publication.
---

# Load Dictionary for Batch Handoff

## Purpose
Attach the account dictionary to the workbook to enable downstream operations requiring account-level data linkage.

## When to Use
When the worksheet requires `dictionary_attached` as a prerequisite for mapping, indexing, or publication. This operation must precede steps that depend on account dictionary linkage.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock (if required by tool constraints)

## Workflow
[reuse skill: load-dictionary | when: dictionary linkage required | provides: dictionary_attached]
1. Call `load_dictionary` to produce `dictionary_attached`
2. Verify `dictionary_attached` is in `available_outputs` via `inspect`
3. Proceed to subsequent operations requiring dictionary linkage

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load_dictionary` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: Required before `map_lines`, `index_accounts`, or `publish` when dictionary linkage is needed
- Tool-specific: Only produces `dictionary_attached`; no other outputs

## Output
`dictionary_attached` - Attached account dictionary enabling account-to-reporting-line linkage for subsequent processing
