# Complete skill directory

## File SKILL.md

---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always include sections 'a' (Position and Start Date) and 'b' (Contact Details). Include section 'c' (Training Session and Date) if cohort_training is true. Include section 'd' (Relocation Contact and Deadline) if cross_city_move and support_requested are both true. Include section 'e' (Remote Work Instructions) if normally_remote is true. Refer to [references/applicability-evidence.md](references/applicability-evidence.md) for exact conditions. Validate field values by directly copying from reference material.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify attributes (cohort_training, cross_city_move, support_requested, normally_remote). 2. Include sections 'a' and 'b' unconditionally. 3. Add conditional sections based on flags: 'c' if cohort_training is true, 'd' if cross_city_move and support_requested are true, 'e' if normally_remote is true. 4. Validate all fields against reference data exactly. 5. Confirm no duplicates before submission. For detailed field validation guidance, see [references/field-validation.md](references/field-validation.md).


## File references/applicability-evidence.md

## Applicability Examples
- cohort_training=true → include section 'c'
- cross_city_move=true AND support_requested=true → include section 'd'
- normally_remote=true → include section 'e'
- Always include sections 'a' and 'b'

## File references/field-validation.md

## Field Validation
Copy field values verbatim from reference material. Verify exact matches for all sections to ensure full credit.

