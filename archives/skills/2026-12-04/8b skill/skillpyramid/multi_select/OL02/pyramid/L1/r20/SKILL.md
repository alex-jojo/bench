---
name: multi-select-ol02-r20
description: |
  Verifies access_slot date against reference data when section f is included
---

# Access Slot Date Verification

## Purpose
Validates the `access_slot` field against reference data when section `f` is included in the onboarding letter.

## When to Use
Triggered when section `f` (Access Slot) is included in the draft, which occurs when `normally_remote` is true (per section-inclusion-rules).

## Inputs / Expected Context
- `access_slot`: Date and time string in "YYYY-MM-DD HH:MM UTC" format
- `start_date`: Reference date for validation
- `section_inclusion_rules`: Reuse reference to determine section inclusion

## Workflow
[reuse skill: section-inclusion-rules | when: normally_remote is true | provides: section f inclusion status]
1. Confirm section `f` is included via the reuse reference
2. Extract `access_slot` value from the draft
3. Compare `access_slot` to `start_date` (e.g., "2027-11-29 11:00 UTC")
4. Fail if mismatched (e.g., "2028-07-17 14:00 UTC" vs "2027-11-29 11:00 UTC")
5. Pass if values match exactly

## Verification
- Confirm `access_slot` matches reference data when section `f` is included
- Ensure no validation occurs when section `f` is excluded

## Constraints / Guardrails
- Only validates `access_slot` when section `f` is included
- Requires exact date/time match (no tolerance for time zones or formatting differences)
- Does not handle date calculation logic - relies on section inclusion rules

## Output
- Boolean result indicating date validity
- No output if section `f` is excluded
