# Complete skill directory

## File SKILL.md

---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use the five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine section inclusion:
- Section a: Always required
- Section b: Required if cross_city_move is true
- Section c: Required if cohort_training is true
- Section d: Required if support_requested is true
- Section e: Required if normally_remote is true
- Section f: Required if company_equipment is true
- Section g: Required if benefit_name is present or company_equipment is true
- Section h: Required if cross_city_move is true
Check reference data against flags before writing fields. Ensure each section appears exactly once; duplicates invalidate the letter.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Map reference data to section fields using the provided values
2. Evaluate flags (cohort_training, company_equipment, etc.) to determine required sections
3. Populate fields directly from reference data (e.g., 'handover_method', 'relocation_deadline')
4. Avoid adding unneeded sections (c, f) unless explicitly required
5. Check for duplicates/extra sections before submission
6. Validate field values against reference sheet for accuracy
7. Submit only after confirming all sections are correctly populated and no extra sections are added


## File references

## Field Mappings
- position: from work order
- start_date: from work order
- cohort_training: boolean value from flags
- company_equipment: boolean value from flags
- cross_city_move: boolean value from flags
- support_requested: boolean value from flags
- access_slot: must match start_date's time (e.g., 2027-08-09 09:30 UTC)

