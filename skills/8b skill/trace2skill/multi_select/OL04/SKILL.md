# Complete skill directory

## File SKILL.md

---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Key Requirements
- Section 'a': Always required
- Section 'd': Required if `company_equipment` is false
- Section 'e': Required if `support_requested` is true AND (`cross_city_move` OR `normally_remote`) is true
- Section 'c': Required if `cohort_training` is true
- Section 'x': Required only if `support_requested` AND `company_equipment` are true

Always include sections mandated by flag values, even if reference sheet indicates 'does not apply'.

### Section Conditions
- **Section 'c' (Training Details):** Only include if `cohort_training` is true.
- **Section 'd' (Handover Details):** Include if `cross_city_move` or `support_requested` is true. Validate handover date is after start date.
- **Section 'e' (Equipment Details):** Include if `company_equipment` is true.
- **Section 'f' (Remote Work):** Include if `normally_remote` is true.
- **Section 'g' (Relocation Support):** Include if `support_requested` and `cross_city_move` are both true.

A section is required if it matches **at most two** of the five flags (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate uniqueness: Check draft for duplicate sections before writing.
2. Verify field values against reference material.
3. Check all attribute pairs (e.g., `support_requested` + `normally_remote`).
4. Apply policy to determine required sections based on five attributes.
5. Write sections with exact field values from the work order.
6. Submit only when all required sections are present once with correct fields.

1. Check attributes against applicability rules in priority order: Position/Start Date > Contact Details > Training > Equipment > Remote Work Policy
2. Use reference material to copy field values exactly
3. Track written sections to prevent duplicates
4. Validate all fields match current work order values
5. Submit only after confirming all required sections are correctly included


## Validation Checklist

Use this checklist:
- [ ] Cross-check section applicability against flag combinations
- [ ] Ensure all fields match reference values exactly
- [ ] Submit only after all required sections are correctly included

- [applicability-evidence](references/applicability-evidence.md)

## File references/applicability-evidence.md

## Section Requirements
- Section 'e' required if cross_city_move is true
- Section 'g' required if company_equipment is true or cross_city_move is true
- Section 'a' required only once
Check for duplicates before appending

