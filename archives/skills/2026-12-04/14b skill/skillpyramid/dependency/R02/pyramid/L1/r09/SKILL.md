---
name: dependency-r02-r09
description: |
  Provisional Skill: Dictionary Attachment Workflow with Reuse
---

# Dictionary Attachment Workflow with Reuse

## Purpose
Attach the account dictionary and delegate downstream mapping operations to a shared workflow.

## When to Use
When the deliverable requires `dictionary_attached` and potentially `mapped_rows` through a shared mapping process.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts` or `map_lines` operations

## Workflow
1. Apply `expand_account` to produce `account_expanded`
2. Apply `load_dictionary` to produce `dictionary_attached`
3. [reuse skill: index-accounts-map-lines | when: mapped_rows needed | provides: mapped_rows]

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after step 2. If `mapped_rows` is required, verify it appears after step 3.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot be applied if `account_expanded` or `dictionary_attached` already exist
- Avoids redundant operations by assuming no prior indexing/mapping
- Shared mapping workflow requires `dictionary_attached` and `source_rows` to be available

## Output
`dictionary_attached` with optional delegation to produce `mapped_rows` via shared workflow
