---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence. All section inclusions must be validated against work_order flags and field values must match reference data exactly.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Section Inclusion Rules
1. **Mandatory sections**: Always include sections a (position/start date), b (contact info), and f (access slot) in every onboarding letter.
2. **Conditional sections**:
   - Include section c (equipment) if `cohort_training` is true.
   - Include section e (relocation) if **both** `cross_city_move` and `support_requested` are true.
   - Include section d (company equipment) if `company_equipment` is true.
3. **Exclusions**: Section x (referral_code) is never required when `support_requested`, `cross_city_move`, or `normally_remote` are true.
4. **Validation**: Before appending any section, verify:
   - All inclusion conditions are met.
   - Field values are directly mapped from work_order attributes (e.g., `access_slot` → section f's access_slot field).
   - No duplicate sections are added.

### Field Mapping Rules
- Section a: Use `position` and `start_date` from work_order.
- Section b: Use `contact_name` and `contact_email` from work_order.
- Section f: Use `access_slot` from work_order.
- Section e: Use `relocation_contact` and `deadline` from work_order.
- Section d: Use `equipment_type` and `pickup_date` from work_order.
- Section c: Use `training_start` and `training_duration` from work_order.

### Guardrails
- Never assume a section is universally required without checking its conditional triggers.
- Reject any section with mismatched field values or incorrect inclusion conditions.
- Before submission, cross-check all required sections against work_order flags using the reference sheet.