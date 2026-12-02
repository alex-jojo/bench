---
name: onboarding-letter-section-inclusion-rules
description: |
  Determines required onboarding letter sections based on employee attributes (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Provides a unified rule set for including required sections in onboarding letters based on employee attributes.

## When to Use
- When determining which sections to include in an onboarding letter
- When resolving conflicts between attribute-based rules and fixed policy requirements
- When implementing section inclusion logic for employee onboarding

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Reference data for section fields
- Policy rules for section inclusion

## Workflow
1. **Always Required Sections**:
   - Section a (position, start_date): Always included
   - Section b (contact_name, contact_email): Always included

2. **Conditional Sections**:
   - Section c (training_session, training_date): Included if cohort_training is true
   - Section d (handover_method, handover_date): Included if cross_city_move is true
   - Section e (relocation_contact, relocation_deadline): Included if cross_city_move is true or support_requested is true
   - Section f (access_slot): Included if normally_remote is true

3. **Fixed Policy Requirements**:
   - No section is included more than once
   - Section fields must match reference data
   - Relocation sections (e) are only included if cross_city_move is true

4. **Excluded Sections**:
   - Section g (benefit_name): Not required based on current attributes
   - Section x (referral_code): Included only if explicitly requested

## Verification
- Check that all required sections are included exactly once
- Verify that section fields match reference data
- Confirm that no section is included more than once
- Ensure that relocation sections (e) are only included when cross_city_move is true

## Constraints / Guardrails
- No section may be included more than once
- Section fields must match reference data
- Relocation sections (e) are only included if cross_city_move is true
- Training sections (c) are only included if cohort_training is true
- Access slot (f) is only included if normally_remote is true

## Output
A complete onboarding letter with all required sections included exactly once, with correct field values based on employee attributes and reference data.
