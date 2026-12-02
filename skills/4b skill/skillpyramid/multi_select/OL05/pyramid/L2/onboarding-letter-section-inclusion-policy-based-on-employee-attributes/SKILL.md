---
name: onboarding-letter-section-inclusion-policy-based-on-employee-attributes
description: |
  High-level policy for determining required onboarding letter sections based on employee attributes.
---

# Onboarding Letter Section Inclusion Policy Based on Employee Attributes

## Purpose
Provides a framework for determining which sections of an onboarding letter are required based on five employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote.

## When to Use
When generating onboarding letters for employees, to determine which sections (e.g., training, relocation, access slot) should be included based on the five attributes.

## Inputs / Expected Context
- `cohort_training`: Boolean indicating if the employee attends cohort training.
- `company_equipment`: Boolean indicating if the company provides equipment.
- `cross_city_move`: Boolean indicating if the employee is moving from another city.
- `support_requested`: Boolean indicating if the employee requested relocation support.
- `normally_remote`: Boolean indicating if the employee usually works remotely.

## Workflow
1. Evaluate the five attributes to determine required sections.
2. Include sections based on the following rules:
   - **Always required**: Position/start_date (section a), contact info (section b).
   - **Conditional on attributes**:
     - `cohort_training` → Training session (section c).
     - `cross_city_move` → Handover method/date (section d), relocation contact/deadline (section e).
     - `support_requested` → Relocation contact/deadline (section e).
     - `normally_remote` → Access slot (section f).
     - `company_equipment` → Equipment details (section g).
   - **Excluded if attributes are false**: Sections related to attributes not met (e.g., no cross-city move → no relocation sections).
3. Ensure no duplicate sections and that all required sections are included.

## Verification
- Confirm that all required sections are included based on the attributes.
- Validate that no unnecessary sections are added.
- Check that field values in included sections match the reference data.

## Constraints / Guardrails
- The policy is fixed but may have unresolved cases where section inclusion depends on untested factors (e.g., department-specific requirements).
- Sections are included only when explicitly required by the attributes, not all referenced fields.
- Duplicate sections are invalid and result in task failure.

## Output
A list of sections included in the onboarding letter, determined by the five attributes and the fixed policy rules.
