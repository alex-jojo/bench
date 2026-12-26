---
name: onboarding-letter-section-inclusion-policy
description: |
  Conditional inclusion of onboarding letter sections based on work order flags and reference data validation.
---

# Onboarding Letter Section Inclusion Policy

## Purpose
Define rules for including specific sections in onboarding letters based on work order flags and ensure field values match reference data exactly.

## When to Use
When generating onboarding letters for new employees, using the provided work order flags and reference data.

## Inputs / Expected Context
- Work order flags: `normally_remote`, `cross_city_move`, `support_requested`, `cohort_training`, `company_equipment`
- Reference data fields (e.g., `position`, `start_date`, `contact_name`, `training_session`, `relocation_contact`, etc.)

## Workflow
1. **Always Include**:
   - Section **a** (position, start_date)
   - Section **b** (contact_name, contact_email)

2. **Conditionally Include**:
   - **Section c** (training_session, training_date) if `cohort_training` is true.
   - **Section d** (handover_method, handover_date) if `company_equipment` is true.
   - **Section e** (relocation_contact, relocation_deadline) if both `cross_city_move` and `support_requested` are true.
   - **Section f** (access_slot) if `normally_remote` is true.

3. **Validation**:
   - Ensure all field values are copied **exactly** from the reference data.
   - Avoid duplicate sections (only the first valid instance is rewarded).

## Verification
- Confirm all required sections are included based on flag conditions.
- Verify field values match reference data.
- Ensure no duplicate sections are present in the draft.

## Constraints / Guardrails
- Sections may depend on up to two attributes, but not more.
- Incorrect field values (e.g., wrong dates) invalidate the entire letter.
- Duplicate sections (even if correct) result in task failure.

## Output
A complete onboarding letter draft with exactly one copy of every required section, all fields correctly populated from reference data, and no duplicates.
