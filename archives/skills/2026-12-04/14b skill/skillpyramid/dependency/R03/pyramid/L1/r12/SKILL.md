---
name: dependency-r03-r12
description: |
  Ensure account index generation depends on dictionary attachment before reuse
---

# Account Index Prerequisite Validation

## Purpose
Validate that [reuse skill: index-accounts | when: account index needed | provides: account_index] is only applied after `load_dictionary` has attached the account dictionary, ensuring `dictionary_attached` is present as a prerequisite.

## When to Use
When verifying that the shared account indexing operation is called correctly with `dictionary_attached` already available in the worksheet context.

## Inputs / Expected Context
- Base worksheet with exposed account groups
- `dictionary_attached` already present (from prior `load_dictionary` execution)

## Workflow
1. Confirm `dictionary_attached` exists in `available_outputs`
2. [reuse skill: index-accounts | when: dictionary is attached | provides: account index generation]
3. Verify `account_index` appears in `available_outputs`

## Verification
Check that `account_index` is explicitly listed in `available_outputs` after executing the reuse reference.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet
- Cannot be used if `dictionary_attached` is missing (would void the candidate)
- Does not handle dictionary attachment itself, only validates prerequisite state

## Output
Validated execution of shared [reuse skill: index-accounts | when: account index needed | provides: account_index] with proper `dictionary_attached` prerequisite
