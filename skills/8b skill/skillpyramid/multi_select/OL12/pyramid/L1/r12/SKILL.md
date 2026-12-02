---
name: multi-select-ol12-r12
description: |
  Section Inclusion Based on Attributes and Field Accuracy
---

# Section Inclusion Based on Attributes and Field Accuracy  

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes and field accuracy requirements.

## When to Use
When generating an onboarding letter with conditional section inclusion based on employee attributes and exact field value matching.

## Inputs / Expected Context
- Employee's attributes: `cross_city_move`, `cohort_training`, `support_requested`, `normally_remote`
- Reference values for all sections, including conditional sections

## Workflow
1. [reuse skill: always-required-sections | when: foundational sections needed | provides: Position & Start Date, Contact Info]
2. If `cross_city_move` is true, include relocation-related sections (e.g., `relocation_contact`, `relocation_deadline`)
3. If `cohort_training` is true, include training session details from section `f` with exact `access_slot` value from reference
4. Validate all fields against reference values for correctness

## Verification
Confirm:
- Sections a/b are present via reuse reference with correct values
- Conditional sections match attribute requirements
- All fields exactly match reference values

## Constraints / Guardrails
- Must use exact reference values for all fields
- Cannot omit sections a/b (handled via reuse)
- Conditional logic must align with attribute states

## Output
Onboarding letter containing mandatory sections a/b and conditionally required sections based on employee attributes, with all fields matching reference values
