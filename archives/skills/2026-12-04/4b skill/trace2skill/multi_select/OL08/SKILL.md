---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use the five flags (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) to determine section inclusion. Include:
- Cohort training section if cohort_training = true
- Company equipment section if company_equipment = true
- Cross-city move section if cross_city_move = true
- Relocation support section if support_requested = true
- Remote work section if normally_remote = true

Evaluate each section's requirement based on the five attributes. Only include sections that apply to the employee's profile. Omit sections not required by any attribute.

For date fields (access_slot, start_date): verify against reference data. Include section 'd' if cross_city_move is true and company_equipment is true. Include section 'g' if support_requested is true. Include section 'h' if cross_city_move is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Validate all five flags to determine required sections
2. For each required section, populate fields using reference data
3. Add sections in any order but verify all fields match reference values
4. Submit only after all sections are correctly added with no duplicates. Ensure exactly one copy of each required section with correct fields before submission.

Check date fields (access_slot, start_date) against reference data. Ensure section 'd' is included if cross_city_move and company_equipment are true. Validate section 'g' for support_requested and section 'h' for cross_city_move.


## references

### date-validation.md

### Date Field Verification
Ensure access_slot and start_date fields match reference data exactly. Use the reference's timestamp format (YYYY-MM-DD HH:MM UTC).

### applicability-evidence.md
This reference explains how to map flags to sections and fields based on the policy.