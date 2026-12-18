---
name: dependency-r12-r08
description: |
  Expand account, store, and period groups to produce source_rows, enabling direct publication after dictionary attachment.
---

# Expand Groups for Source Rows

## Purpose
Expand account, store, and period groups to produce source_rows, enabling direct publication after dictionary attachment.

## When to Use
When the worksheet requires "one original posting per row with period, store, source account, and signed amount" as the deliverable, and `dictionary_attached` is already available.

## Inputs / Expected Context
- Base worksheet with `account_index` in `starting_stock`.
- No existing `dictionary_attached` output.
- `load_dictionary` must be called first to attach the dictionary.

## Workflow
1. [reuse skill: load-dictionary | when: dictionary not attached | provides: dictionary_attached]
2. Expand `account_expanded`, `store_expanded`, and `period_expanded` groups via `expand_account`, `expand_store`, and `expand_period` in any order.
3. Confirm `source_rows` is available via `inspect`.
4. Apply `publish` directly once `source_rows` is confirmed.

## Verification
Check that `dictionary_attached` appears in `available_outputs` after step 1, and `source_rows` is available before publication.

## Constraints / Guardrails
- Requires `load_dictionary` to be called first; skipping it voids the candidate.
- Must include `account_index` in `starting_stock` or `available_outputs`.
- Publication fails if `source_rows` is not fully expanded.

## Output
`source_rows` output, ready for direct publication after dictionary attachment and group expansions.
