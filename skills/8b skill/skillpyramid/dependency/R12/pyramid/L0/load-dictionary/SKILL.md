---
name: load-dictionary
description: |
  Attach the account dictionary to the workbook, a prerequisite for mapping, aggregation, and publication.
---

# Load Dictionary

## Purpose
Attach the account dictionary to the workbook to enable subsequent operations like mapping, aggregation, and publication.

## When to Use
When the worksheet requires dictionary attachment to link source accounts to supplier records, typically before mapping or aggregation steps.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.

## Workflow
[reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary linkage]
1. Call `load_dictionary` to attach the dictionary.
2. Confirm availability via `inspect` (optional but recommended).
3. Proceed to subsequent operations like `map_lines` or `aggregate` once dictionary is attached.

## Verification
Check that `dictionary_attached` appears in `available_outputs` after `load_dictionary` is called.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or available_outputs.
- Cannot be applied if `dictionary_attached` already exists.
- Failure to meet prerequisites voids the candidate irreversibly.

## Output
`dictionary_attached` output, confirming the dictionary is attached and ready for use in subsequent steps.
