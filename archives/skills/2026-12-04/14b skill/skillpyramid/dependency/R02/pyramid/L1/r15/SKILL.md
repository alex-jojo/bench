---
name: dependency-r02-r15
description: |
  Prerequisite Validation for Mapping Operations (Revised)
---

# Prerequisite Validation for Mapping Operations

## Purpose
Ensure `source_rows` and `dictionary_attached` are present before initiating mapping workflows that depend on `index_accounts` → `map_lines`.

## When to Use
Before executing any mapping operation that requires `mapped_rows` output, especially when `source_rows` availability is uncertain.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts` or `map_lines` operations

## Workflow
1. [reuse skill: index-accounts-map-lines | when: mapping required | provides: mapped_rows]
   - This delegates to the shared workflow of building an account index and mapping lines
2. Confirm `mapped_rows` appears in `available_outputs`

## Verification
Check that `mapped_rows` is present in `available_outputs` after step 1 completes, confirming successful indexing and mapping.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present before reuse
- Cannot be applied if `mapped_rows` already exists
- Avoids redundant operations by assuming no prior indexing/mapping

## Output
Validation confirmation that `mapped_rows` was successfully generated through the shared workflow
