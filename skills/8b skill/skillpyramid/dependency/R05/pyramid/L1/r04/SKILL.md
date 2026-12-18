---
name: dependency-r05-r04
description: |
  Dictionary Attachment for Batch Handoff with Reuse of Load Dictionary
---

# Dictionary Attachment for Batch Handoff with Reuse of Load Dictionary

## Purpose
Attach the account dictionary to the workbook via a reusable `load-dictionary` operation, enabling downstream processing for mapping and publication.

## When to Use
When the worksheet requires `dictionary_attached` as a prerequisite for mapping, indexing, or publication. This skill assumes the starting_stock contains `base_worksheet` and `account_index`, which are required for `load-dictionary` to function without voiding the candidate.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `account_index` from starting_stock (required by `load-dictionary`)

## Workflow
[reuse skill: load-dictionary | when: dictionary linkage required | provides: dictionary_attached]
1. Reuse `load-dictionary` to produce `dictionary_attached`
2. Verify `dictionary_attached` is in `available_outputs` via `inspect`
3. Proceed to subsequent operations requiring dictionary linkage

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load-dictionary` execution. Failure to produce this output voids the candidate.

## Constraints / Guardrails
- Single-use operation: Cannot be reapplied if already performed
- Mandatory prerequisite: Required before `map_lines`, `index_accounts`, or `publish` when dictionary linkage is needed
- Tool-specific: Only produces `dictionary_attached`; no other outputs

## Output
`dictionary_attached` - Attached account dictionary enabling account-to-reporting-line linkage for subsequent processing
