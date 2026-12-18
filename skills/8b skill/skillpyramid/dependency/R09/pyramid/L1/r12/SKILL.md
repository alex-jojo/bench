---
name: dependency-r09-r12
description: |
  Provisional Skill: Dictionary Attachment Dependency with Group Expansion
---

# Provisional Skill: Dictionary Attachment Dependency with Group Expansion  
## Purpose
Ensure dictionary attachment succeeds by first expanding required groups via the `expand-group` atomic operation.

## When to Use
When the deliverable requires `dictionary_attached` but fails due to missing group expansions.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for group expansion.

## Workflow
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]
2. Apply `load_dictionary` to attach the account dictionary.
3. Verify `dictionary_attached` is available in `available_outputs`.

## Verification
Check that `dictionary_attached` is available in `available_outputs` after successfully applying `load_dictionary`.

## Constraints / Guardrails
- The group expansion must be performed before `load_dictionary`.
- The `expand-group` skill must be used for the specific group type (store, period, or account).
- This operation is single-use and voids the candidate if reapplied.

## Output
The `dictionary_attached` output as required by the deliverable.
