---
name: dependency-r12-r02
description: |
  Expand store group after dictionary attachment, reusing load-dictionary for prerequisite
---

# Store Expansion with Dictionary Prerequisite

## Purpose
Expand the store group to produce `store_expanded` after ensuring the account dictionary is attached via `load-dictionary`.

## When to Use
When the worksheet requires `store_expanded` as the sole output and depends on an attached dictionary for context.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- `account_index` must be present in `starting_stock` or available_outputs.

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary attachment]
2. Call `expand_store` to open the store group.
3. Confirm `store_expanded` appears in `available_outputs` via `inspect` (optional but recommended).
4. Proceed to publication once `store_expanded` is confirmed.

## Verification
Check that `dictionary_attached` and `store_expanded` both appear in `available_outputs` after execution.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or available_outputs.
- Cannot be applied if `dictionary_attached` already exists.
- Failure to meet prerequisites voids the candidate irreversibly.
- `expand_store` must be called after `load_dictionary` to ensure proper context.

## Output
`store_expanded` output, confirming the store group is expanded and ready for publication.
