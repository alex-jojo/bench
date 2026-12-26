---
name: dependency-r02-r20
description: |
  Avoid mapping when source rows are required by checking deliverable needs
---

# Avoid Mapping When Source Rows Are Required

## Purpose
Prevent irreversible mapping operations when deliverables explicitly require preservation of source_rows.

## When to Use
When the required deliverable demands `source_rows` and the worksheet contains `source_rows` but lacks `mapped_rows`

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `index_accounts` or `map_lines` operations
- Deliverable specification indicating requirement for `source_rows`

## Workflow
1. [reuse skill: index-accounts-map-lines | when: deliverable does not require source_rows | provides: mapped_rows]
2. If deliverable requires `source_rows`, skip mapping operations entirely
3. If deliverable requires `mapped_rows`, apply the shared index-mapping workflow

## Verification
Confirm `source_rows` remain in `available_outputs` if deliverable requires them, or `mapped_rows` appears if deliverable requires mapping output

## Constraints / Guardrails
- Requires explicit verification of deliverable requirements before applying mapping
- Cannot be applied if `source_rows` are already overwritten
- Must check deliverable specifications before using shared mapping workflow
- Only applies when `source_rows` are explicitly required in the deliverable

## Output
Either preserved `source_rows` (when required) or `mapped_rows` (when required), depending on deliverable specifications
