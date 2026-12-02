# Complete skill directory

## File SKILL.md

---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

### Section Inclusion Conditions
Evaluate each section against these attribute rules:
- **Section c (Equipment Issuance):** Required if `company_equipment: true`
- **Section d (Relocation Support):** Required if `support_requested: true` AND `cross_city_move: true`
- **Section e (Cohort Training):** Required if `cohort_training: true`
- **Section f (Remote Work Setup):** Required if `normally_remote: true`
- **Section g (Cross-City Onboarding):** Required if `cross_city_move: true`
- **Section i (Relocation Details):** Required if `cross_city_move: true` (regardless of `support_requested`)
- **Section h (Benefits):** Required if `benefit_name` field is present in reference data
- **Section handover_details:** Always required with `handover_method` and `handover_date` fields

## Procedure

### Step-by-Step Section Inclusion
1. Evaluate all five attributes from the work order (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`).
2. For each section in the catalog:
   a. Check if its inclusion condition is met (see Applicability rules)
   b. If yes, call `write_section()` with fields directly copied from the work order
3. Verify no duplicates are added (duplicates earn 0 reward)
4. Cross-check draft against flag-to-section mappings in [Applicability Rules](references/applicability.md)
5. Submit only when all required sections are included with correct field values

### Field Verification Requirements
- Copy fields verbatim from the work order (e.g., `relocation_contact` → `relocation_contact`)
- Confirm all required fields are explicitly present in the work order's reference data
- Ensure `handover_details` is always included with `handover_method` and `handover_date` fields


## File references/applicability.md

---
name: applicability-rules
description: Conditional logic for section inclusion based on employee attributes
---
# Section Inclusion Policy

Each section is included based on these conditions:

## Section A: Core Onboarding Details
Always required (universal inclusion) - contains position, start_date, and other mandatory fields.

## Section B: Training Details
Required if: `cohort_training` = true

## Section C: Relocation Support
Required if: `support_requested` = true AND `cross_city_move` = true

## Section D: Work Arrangement
Required if: `normally_remote` = true

## Section E: Equipment Allocation
Required if: `company_equipment` = true

## Section F: Cross-City Onboarding
Required if: `cross_city_move` = true

## Section G: Relocation Details
Required if: `cross_city_move` = true (regardless of `support_requested`)

## Section H: Benefits
Required if: `benefit_name` field is present in reference data

## Section I: Handover Details
Always required with `handover_method` and `handover_date` fields

