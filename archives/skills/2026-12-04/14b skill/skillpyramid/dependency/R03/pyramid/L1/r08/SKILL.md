---
name: dependency-r03-r08
description: |
  Provisional Skill for Work Order Processing with Account Index Reuse
---

# Provisional Skill for Work Order Processing with Account Index Reuse

## Purpose
Provide a reusable atomic capability to unlock `source_rows` via `expand_period`, while delegating account indexing to the shared `index-accounts` skill.

## When to Use
When the worksheet requires generating `source_rows` as a deliverable, and `dictionary_attached` is present (enabling reuse of `index-accounts` if needed).

## Inputs / Expected Context
- Base worksheet with exposed period groups
- `dictionary_attached` already present (from prior `load_dictionary`) to enable reuse of `index-accounts` if required
- Optional: `expand_store` and `expand_account` may be present but are not definitively required

## Workflow
1. Apply the `expand_period` tool to the worksheet.
2. [reuse skill: index-accounts | when: account index needed | provides: account_index]
3. Confirm `source_rows` appears in `available_outputs`.

## Verification
Check that `source_rows` is explicitly listed in `available_outputs` after execution.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet to enable reuse of `index-accounts`.
- Cannot be used if `dictionary_attached` is missing (would void the candidate).
- `expand_store` and `expand_account` are optional and may be omitted unless required by downstream steps.

## Output
`source_rows` (deliverable output for the work order)
