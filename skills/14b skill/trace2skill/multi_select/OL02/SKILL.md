# Complete skill directory

## File SKILL.md

---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Evaluate work order flags (cross_city_move, support_requested, company_equipment, cohort_training, normally_remote) and reference data fields to determine required sections. Each section's inclusion depends on specific flag combinations and explicit field presence:

- **Mandatory Baseline Sections**: Sections a (employee info) and b (start details) are always required as they contain position, start date, and contact information.
- **Conditional Section Rules**:
  - Section d (Relocation Details) and e (Relocation Support) are required if cross_city_move=true (regardless of support_requested)
  - Section c (Equipment) is required if company_equipment=true
  - Section f (Access Slot) is required if normally_remote=true
  - Section t (Training Schedule) is required if training_session or training_date fields exist
  - Section h (Handover Plan) is required if handover_method or handover_date fields exist
  - Section r (Referral Code) is required if referral_code exists in work order
  - Section z (No Equipment Confirmation) is required if company_equipment=false
- **Reference Data Priority**: Include sections directly derived from explicit reference data fields (e.g., position, start date, contact info) rather than inferring from flags alone.

## Procedure

1. Always write sections a and b first using mandatory fields from the work order (position/start_date, contact details).
2. Check flags:
   - If cross_city_move=true, write sections d and e with fields from the work order
   - If company_equipment=true, write section c with equipment_type, issuance_date, pickup_location
   - If normally_remote=true, write section f with access_slot details
   - If training_session or training_date exist, write section t
   - If handover_method or handover_date exist, write section h
   - If referral_code exists, write section r
   - If company_equipment=false, write section z
3. Copy field values **directly from** the work order's reference data (e.g., use 'TR-3924' exactly as provided)
4. Validate each section's fields against the work order data using exact reference values (e.g., 'desk pickup' for handover_method)
5. Scan the draft to confirm no section is duplicated
6. Submit immediately after all required sections are correctly appended to avoid exceeding the 12-call budget

- See [applicability-evidence](references/applicability-evidence.md) for flag-to-section mapping and validation examples

- See [field-validation](references/field-validation.md) for field validation checklist details


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Flag-to-section mapping, field presence triggers, and validation examples
---
# Applicability Evidence Reference

## Flag-to-Section Rules
| Flag Combination | Required Section |
|------------------|------------------|
| cross_city_move: true | Sections d (Relocation Details), e (Relocation Support) |
| company_equipment: true | Section c (Equipment) |
| normally_remote: true | Section f (Access Slot) |
| training_session/training_date present | Section t (Training Schedule) |
| handover_method/handover_date present | Section h (Handover Plan) |
| referral_code present | Section r (Referral Code) |
| company_equipment: false | Section z (No Equipment Confirmation) |

## Field Presence Triggers
- Section a requires 'position/start_date' in reference data
- Section b requires 'training_session' field presence
- Section f requires 'remote_work_schedule' field presence
- Section d requires 'handover_method' field presence

## Validation Patterns
- handover_method must use exact reference values (e.g., 'desk pickup', 'warehouse pickup')
- equipment_type must match company-issued inventory codes
- remote_work_schedule must use ISO 8601 format if normally_remote: true
- Always match reference field names exactly (case-sensitive). Never infer section requirements from conditional flags alone.

## File references/field-validation.md

---
name: field-validation
description: How to validate section fields against work order data
---
# Field Validation Checklist

For each section:
1. Verify field names match the catalog definition
2. Copy values **exactly** from the work order's reference data
3. Do not infer or modify values

Example:
- Section d: use "courier delivery" and "2027-12-20" from reference data
- Section e: use "Pat North" and "2027-12-27" from reference data
- Section z: use {"Equipment Issued": "No"} as specified

