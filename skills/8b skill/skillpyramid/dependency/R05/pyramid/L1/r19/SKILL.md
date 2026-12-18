---
name: dependency-r05-r19
description: |
  Ensure dictionary attachment before publication with reuse of load-dictionary
---

# Dependency R05 R19: Publication with Dictionary Prerequisite

## Purpose
Enable publication by ensuring the account dictionary is attached to the worksheet through a reusable load-dictionary operation.

## When to Use
When publishing requires `dictionary_attached` as a prerequisite. This skill delegates dictionary attachment to a standardized skill to ensure consistency across workflows.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` via reuse of `load-dictionary` (not directly produced here)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary_attached]
2. Verify `dictionary_attached` appears in `available_outputs` via `inspect`
3. Execute `publish` only if `dictionary_attached` is confirmed

## Verification
Confirm `dictionary_attached` is present in `available_outputs` before attempting publication. Missing output will cause publish rejection.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must succeed before `publish`
- Single-use: Cannot reuse `dictionary_attached` after it's been consumed by publication
- No alternative pathways: No other tool produces `dictionary_attached`

## Output
Publication-ready worksheet with `dictionary_attached` dependency satisfied
