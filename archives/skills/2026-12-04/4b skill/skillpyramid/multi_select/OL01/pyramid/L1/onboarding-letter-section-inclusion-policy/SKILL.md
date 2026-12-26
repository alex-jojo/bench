---
name: onboarding-letter-section-inclusion-policy
description: |
  Onboarding Letter Section Inclusion Based on Employee Attributes
---

# Onboarding Letter Section Inclusion Policy

## Purpose
A high-level skill that abstracts the common pattern of determining required onboarding letter sections based on employee attributes, ensuring compliance with the fixed policy and reference data.

## When to Use
- When determining which onboarding letter sections (e.g., contact info, training, relocation) are required based on employee attributes.
- When validating that sections are included exactly once with correct fields and not duplicated.
- When resolving ambiguities between attribute values and section requirements.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for all catalog sections, including fields like `access_slot`, `relocation_deadline`, `benefit_name`.
- Fixed policy: Sections are included based on attribute values, not user requests unless explicitly stated.

## Workflow
1. **Attribute Evaluation**: Assess each employee attribute (e.g., `cross_city_move: true`) to determine required sections.
2. **Section Mapping**: Apply the fixed policy to map attributes to sections (e.g., `support_requested: true` → include relocation sections).
3. **Field Validation**: Ensure all required sections include correct fields from the reference data (e.g., `access_slot: 2027-11-29 11:00 UTC`).
4. **Duplicate Check**: Verify that each section is included exactly once, with no duplicates.
5. **Exclusion Logic**: Exclude sections when attributes do not trigger inclusion (e.g., `cohort_training: false` → exclude training section).

## Verification
- All required sections are included with correct fields.
- No sections are duplicated or omitted based on attribute rules.
- The final draft matches the reference data for included sections.

## Constraints / Guardrails
- Sections are included only if their attributes are true or fields are explicitly provided in the reference.
- Duplicates of sections invalidate the draft, even if the first copy is correct.
- Relocation sections are required only when `cross_city_move` and `support_requested` are true.
- Benefits sections are included only if `company_equipment` is true, as per the reference.

## Output
A correctly formatted onboarding letter with all required sections included exactly once, using the reference data and fixed policy. Sections are determined by employee attributes, with no duplicates or missing fields.
