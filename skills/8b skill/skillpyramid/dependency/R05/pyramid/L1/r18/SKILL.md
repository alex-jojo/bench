---
name: dependency-r05-r18
description: |
  Ensure dictionary attachment before store expansion to satisfy deliverable requirements
---

# Store Expansion with Dictionary Prerequisite

## Purpose
Produce `store_expanded` by first attaching the account dictionary, ensuring required context for downstream operations.

## When to Use
When the worksheet requires `store_expanded` as the final output and dictionary linkage is needed for processing.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from prerequisite operations (via reuse)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary attachment needed | provides: dictionary_attached]
2. Call `expand_store` to produce `store_expanded`
3. Verify `store_expanded` is in `available_outputs` via `inspect`
4. Proceed to publication when deliverable is satisfied

## Verification
Confirm `store_expanded` appears in `available_outputs` after required operations. Missing this output invalidates the candidate.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must complete before `expand_store`
- Single-use operations: Cannot reapply `load_dictionary` or `expand_store` once performed
- Failure mode: Missing `dictionary_attached` prevents valid `store_expanded` production

## Output
`store_expanded` - Expanded store group required for final deliverable submission
