---
name: dependency-r02-r12
description: |
  Ensure account dictionary is loaded before indexing and mapping
---

# Account Dictionary Prerequisite

## Purpose
Verify that the account dictionary is attached to the worksheet before executing index-and-map workflows using the shared `index-accounts-map-lines` capability.

## When to Use
When preparing to run `index_accounts` → `map_lines` workflows, to ensure `dictionary_attached` is available and the shared mapping workflow is triggered.

## Inputs / Expected Context
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts` or `map_lines` operations
- `dictionary_attached` must be present (loaded via `load_dictionary`)

## Workflow
1. Confirm `dictionary_attached` is available in `available_outputs`
2. [reuse skill: index-accounts-map-lines | when: mapping needed | provides: mapped_rows]

## Verification
Confirm `mapped_rows` appears in `available_outputs` after reusing index-accounts-map-lines.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present before reuse
- Cannot be applied if `mapped_rows` already exists
- Avoids redundant operations by assuming no prior indexing/mapping

## Output
`mapped_rows` generated through the reused index-accounts-map-lines workflow
