---
name: dependency-r12-r01
description: |
  Expand account group directly to meet deliverable requirements when base worksheet is preloaded, with dictionary attachment as prerequisite.
---

# Dependency R12 R01: Direct Account Expansion

## Purpose
Expand the account group directly to satisfy deliverables requiring `account_expanded` when the base worksheet is already provided, with dictionary attachment as a prerequisite.

## When to Use
When the deliverable explicitly requires `account_expanded` and the base worksheet is preloaded, with the account dictionary attached to enable proper expansion.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- `account_expanded` is the target deliverable.

## Workflow
[reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary for mapping]  
1. Call `load_dictionary` to attach the dictionary.
2. Call `expand_account` to open the exposed account group.
3. Confirm `account_expanded` appears in `available_outputs`.
4. Publish the worksheet immediately as the deliverable is satisfied.

## Verification
Check that `dictionary_attached` and `account_expanded` both appear in `available_outputs` after operations complete.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or `available_outputs`.
- Cannot proceed if `dictionary_attached` is missing and `load_dictionary` fails.
- Publication is immediate upon achieving `account_expanded`; delays may be required for dependent workflows.

## Output
`account_expanded` output, confirming the account group is expanded and ready for publication.
