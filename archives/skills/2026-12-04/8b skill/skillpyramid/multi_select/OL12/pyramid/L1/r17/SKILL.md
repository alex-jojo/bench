---
name: multi-select-ol12-r17
description: |
  Section Inclusion Based on Attribute Combinations with Required Sections Delegated
---

# Section Inclusion Based on Attribute Combinations

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes that determine section inclusion.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `benefit_name`, `cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`
- Reference data containing section fields and attribute values

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `cohort_training` is true, include Section 'c' (Training)
3. If `benefit_name` is present in the reference, include Section 'f' (Benefits)
4. If `cross_city_move` and `support_requested` are both true, include Section 'g' (Relocation Support)
5. If `company_equipment` is true, include Section 'h' (Equipment)

## Verification
Confirm:
- Sections 'a' and 'b' are present with correct fields via the reused skill
- Conditional sections (c, f, g, h) are included based on attribute values
- No extra or duplicate sections are present

## Constraints / Guardrails
- Must strictly follow the reused skill's field requirements for sections 'a' and 'b'
- Conditional sections depend on exact attribute combinations
- Cannot override the reused skill's mandatory section structure

## Output
An onboarding letter containing:
- Always required sections 'a' (Position & Start Date) and 'b' (Contact Info)
- Attribute-dependent sections 'c' (Training), 'f' (Benefits), 'g' (Relocation Support), and 'h' (Equipment) as applicable
