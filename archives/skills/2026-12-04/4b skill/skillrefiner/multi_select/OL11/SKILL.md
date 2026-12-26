---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence and reference data. Sections are included only when their required attributes are explicitly true (e.g., cohort_training = true) and their required fields are explicitly provided in the work order.

## Procedure

1. Check each attribute (cohort_training, cross_city_move, support_requested, company_equipment, normally_remote) against policy requirements for section inclusion.
2. Include section c (training_section) when cohort_training = true with training_session and training_date fields from reference data.
3. Include section d (handover) when cross_city_move = true.
4. Include section e (relocation) when support_requested = true.
5. Include section f (equipment) when company_equipment = true.
6. Include section g (remote) when normally_remote = true.
7. Validate all field values against reference data before appending.
8. Check for duplicate sections before writing.
---