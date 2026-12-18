---
name: dependency-r12-r16
description: |
  Ensure dictionary attachment before mapping operations using load-dictionary
---

# Dictionary Attachment as Prerequisite for Mapping

## Purpose
Enforce dictionary attachment via `load-dictionary` before mapping operations, ensuring required context is available for subsequent processing.

## When to Use
When mapping lines (`mapped_rows`) is required and the worksheet lacks the `dictionary_attached` output. This skill ensures dictionary attachment as a mandatory prerequisite.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data
- No existing `dictionary_attached` output
- `load-dictionary` skill must be available for reuse

## Workflow
1. [reuse skill: load-dictionary | when: dictionary is needed | provides: dictionary_attached]
2. Confirm availability via `inspect` (optional but recommended)
3. Call `map_lines` to assign reporting lines to original postings
4. Proceed to `aggregate` or `publish` as required

## Verification
Check that `dictionary_attached` appears in `available_outputs` after `load-dictionary` execution and that `map_lines` completes without voiding the candidate.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or `available_outputs`
- Cannot proceed if `dictionary_attached` already exists
- Failure to call `load-dictionary` before `map_lines` voids the candidate irreversibly
- `load-dictionary` must be available for reuse in the worksheet

## Output
`mapped_rows` from `map_lines`, with `dictionary_attached` as a prerequisite confirmed
