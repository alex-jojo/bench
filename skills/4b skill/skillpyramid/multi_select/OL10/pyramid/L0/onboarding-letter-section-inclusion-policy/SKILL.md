---
name: onboarding-letter-section-inclusion-policy
description: |
  Policy-driven framework for determining required onboarding letter sections based on employee attributes and work order flags, ensuring compliance with reference sheet values and historical task success criteria.
---

# Onboarding Letter Section Inclusion Policy

## Purpose
A comprehensive framework for determining which onboarding letter sections are required based on employee attributes (support_requested, cross_city_move, cohort_training, normally_remote, company_equipment) and work order flags, ensuring all required sections are included exactly once with correct fields.

## When to Use
- When an employee's attributes and work order flags are provided.
- When the reference sheet specifies values for all sections.
- When the policy mandates flag-driven section inclusion to avoid duplication or exclusion.

## Inputs / Expected Context
- Employee attributes: support_requested, cross_city_move, cohort_training, normally_remote, company_equipment.
- Work order flags and reference sheet values for all sections (a, b, c, d, e, f, g, h, etc.).

## Workflow
1. **Evaluate Flags**: Check each attribute (e.g., support_requested, cross_city_move) to determine required sections.
2. **Apply Rules**:
   - **Section a (Position/Start Date)**: Always required.
   - **Section b (Contact Info)**: Always required.
   - **Section c (Training)**: Required if `cohort_training` is true.
   - **Section d (Handover)**: Required if `cross_city_move` is true.
   - **Section e (Relocation)**: Required if `support_requested` or `cross_city_move` is true.
   - **Section f (Access Slot)**: Required if `normally_remote` is true.
   - **Section g (Benefits)**: Required if `support_requested` is true.
3. **Exclude Unneeded Sections**: Sections not required by flags (e.g., training if `cohort_training` is false) are omitted.
4. **Validate Sections**: Ensure no duplicates, correct fields, and alignment with the reference sheet.

## Verification
- Confirm that all required sections are included exactly once with correct fields.
- Check that excluded sections are not present in the draft.
- Validate that the final draft matches the reference sheet's values for included sections.

## Constraints / Guardrails
- **No Duplicates**: Each section must appear exactly once.
- **Correct Fields**: Fields must match the reference sheet's values.
- **Flag-Driven Inclusion**: Sections are included only if their flags are true.
- **Policy Compliance**: The letter must adhere to the policy's rules for section inclusion.

## Output
A list of required onboarding letter sections (e.g., a, b, d, e, f) based on the employee's attributes and work order flags, ensuring all required sections are included once with correct fields.
