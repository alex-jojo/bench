---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Check the following conditions:
- Include section 'a' (Cohort Training) if cohort_training is true
- Include section 'c' (Company Equipment) if company_equipment is true
- Include section 'd' (Cross City Move) if cross_city_move is true
- Include section 'e' (Relocation Support) if cross_city_move and support_requested are both true
- Include section 'f' (Remote Access) if normally_remote is true
- Include section 'g' (Benefits) if company_equipment is true
- Include section 'h' (Access Information) if normally_remote is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate all five attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Map attributes to required sections using the Applicability rules above
3. For each required section, call write_section with exact field values from the catalog
4. Validate all date fields (e.g. access_slot) and handover_method fields against reference data
5. Check for duplicate sections before adding; remove all but the first instance of each section ID
6. Submit only after all required sections are correctly populated with accurate field values
