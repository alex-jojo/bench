---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

1. **Universal Requirements**: Sections a (position/start date) and b (contact details) are always required in all cases.
2. **Conditional Inclusions**:
   - Section e (relocation details) is required if **support_requested=true** OR **cross_city_move=true**, regardless of other attributes.
   - Section f (access slot) is required if **normally_remote=true**, regardless of other attributes.
   - Section c (cohort training) is required if **cohort_training=true**.
   - Section d (equipment) is required if **company_equipment=true**.
3. **Validation Rules**: 
   - Fields must be copied verbatim from the work order to avoid mismatches.
   - Duplicate sections are strictly prohibited.

## Procedure

1. **Pre-Validation**: Cross-check each section's inclusion against the work order's attributes (support_requested, cross_city_move, normally_remote, etc.) using the above rules.
2. **Write Sections**: Use `write_section()` for each required section, ensuring fields match the work order exactly.
3. **Submission**: Call `submit()` only when all required sections are included once with correct fields.