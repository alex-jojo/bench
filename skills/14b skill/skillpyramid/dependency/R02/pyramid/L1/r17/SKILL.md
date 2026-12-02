---
name: dependency-r02-r17
description: |
  Prerequisite Validation for Aggregation with Delegated Mapping
---

# Prerequisite Validation for Aggregation

## Purpose
Ensure `aggregate` is only applied after `mapped_rows` exists, leveraging a shared mapping workflow.

## When to Use
When validating that `aggregate` has a valid prerequisite (`mapped_rows`) before execution.

## Inputs / Expected Context
- `dictionary_attached` (account dictionary must be loaded)
- `source_rows` (available via expansion or base worksheet)
- No prior `map_lines` execution

## Workflow
1. Inspect available outputs to check for `mapped_rows`
2. [reuse skill: index-accounts-map-lines | when: missing mapped_rows | provides: generates required mapped_rows]
3. Apply `aggregate` only after `mapped_rows` is confirmed in available outputs

## Verification
Confirm `mapped_rows` exists in `available_outputs` before calling `aggregate`. Validate `store_totals` appears after successful aggregation.

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present
- Cannot proceed if `mapped_rows` is missing and shared mapping workflow fails
- Avoids redundant operations by assuming no prior indexing/mapping

## Output
Validated prerequisite state for `aggregate`, with `mapped_rows` guaranteed to exist
