# Complete skill directory

## File SKILL.md

---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Evaluate these conditions:

- **Section 'a'**: Always included
- **Section 'b'**: Required if company_equipment: true
- **Section 'c'**: Required if cohort_training: true
- **Section 'd'**: Required if cross_city_move: true
- **Section 'e'**: Required if normally_remote: true
- **Section 'f'**: Required if company_equipment: false **or** cross_city_move: true
- **Section 'w'**: Required if support_requested: true **and** cross_city_move: true
- **Section 'y'**: Required if company_equipment: true
- **Section 'g'**: Required if cross_city_move: true **and** support_requested: true

Always cross-check against the five attributes before adding sections. See [applicability-evidence.md](references/applicability-evidence.md) for full rules.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. For each section, check its applicability conditions against the attributes
3. Before writing a section, ensure it is not already in the draft
4. Use write_section with exact field names from [field-values.md](references/field-values.md)
5. Validate all required fields match work order flags
6. Write sections in fixed order: a → b → d → e → f → w → y → g to prevent duplicates
7. Submit only when all required sections are present, unique, and fields are correct


## File references/applicability-evidence.md

## Section Requirements
- **Section 'a'**: Always included
- **Section 'b'**: company_equipment: true
- **Section 'c'**: cohort_training: true
- **Section 'd'**: cross_city_move: true
- **Section 'e'**: normally_remote: true
- **Section 'f'**: company_equipment: false or cross_city_move: true
- **Section 'w'**: support_requested: true and cross_city_move: true
- **Section 'y'**: company_equipment: true
- **Section 'g'**: cross_city_move: true and support_requested: true

Duplicate prevention: Only append sections not already in the draft.

## File references/field-values.md

---
name: field-values
description: Exact field value examples from reference sheets
---
Use these values:
- training_session: "TR-3924"
- equipment_list: "LAP-2023, MON-2023"
- relocation_support: "RS-7890"
- remote_setup: "RS-1122"


