---
name: dependency-r12-r18
description: |
  Period expansion requires dictionary attachment via load-dictionary before publication
---

# Period Expansion Precedes Publication with Dictionary Load

## Purpose
Ensure period expansion is completed before publication by first attaching the account dictionary through the load-dictionary skill.

## When to Use
When the work order requires `period_expanded` as a deliverable and `dictionary_attached` is needed to enable expansion operations.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data
- No existing `dictionary_attached` output
- `load-dictionary` must be available in `available_outputs` before expansion steps

## Workflow
1. [reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary_attached]
2. Confirm `dictionary_attached` via `inspect` (optional but recommended)
3. Apply `expand_period` to generate `period_expanded`
4. Apply `expand_account` and `expand_store` as needed
5. Proceed to `publish` only after all prerequisites are met

## Verification
Check that `dictionary_attached` appears in `available_outputs` after step 1  
Verify `period_expanded` is present before invoking `publish`

## Constraints / Guardrails
- Requires `load-dictionary` to be executed first
- Cannot proceed without `dictionary_attached` in `available_outputs`
- Failure to meet prerequisites voids the candidate irreversibly

## Output
`period_expanded` output, confirming period expansion is complete and ready for publication
