# Complete skill directory

## File SKILL.md

---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Requirements
- **Section a (Onboarding Summary):** Always required. Include `position` and `start_date`.
- **Section c (Training Details):** Required if `cohort_training` = true.
- **Section d (Equipment Details):** Required if `company_equipment` = true.
- **Section e (Relocation Support):** Required if `cross_city_move` = true AND `support_requested` = true.
- **Section f (Remote Work Policy):** Required if `normally_remote` = true.
- **Section x (Referral):** Never required. Omit unless explicitly needed by policy.

### Prioritization
Always include sections required by `cohort_training`, `company_equipment`, or valid attribute combinations. Exclude unneeded sections like 'x' even if other conditions are met.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `cohort_training`, `cross_city_move`, `support_requested`, `company_equipment`, and `normally_remote` flags.
2. For `cross_city_move` = true: include sections d and f. If `support_requested` = true, also include section e.
3. For `normally_remote` = true: include section f.
4. For `cohort_training` = true: include section c.
5. For `company_equipment` = true: include section d.
6. Always include section a (onboarding_summary) first.
7. Copy field values verbatim from the [applicability-rules.md](references/applicability-rules.md) reference.
8. Verify no duplicates exist and all required sections are present with correct fields before submitting.


## File references/applicability-rules.md

## Section Applicability Conditions

| Section | Required When | Fields |
|--------|--------------|--------|
| a | Always required | position, start_date |
| c | `cohort_training` = true | training_details, start_date |
| d | `company_equipment` = true | equipment_list, distribution_date |
| e | `cross_city_move` = true AND `support_requested` = true | relocation_contact, relocation_deadline |
| f | `normally_remote` = true | remote_hours, compliance_guidelines |
| x | Never required | - |

Always check attribute combinations before including sections. Use exact field values from this reference.

