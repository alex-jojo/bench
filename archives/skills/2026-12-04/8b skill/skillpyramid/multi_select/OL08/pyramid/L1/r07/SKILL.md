---
name: multi-select-ol08-r07
description: |
  Determines conditional sections for onboarding letters based on employee attributes
---

# Section Inclusion Rules Based on Attributes  
## Purpose
Adds attribute-dependent sections to the foundational onboarding letter structure.

## When to Use
When generating onboarding letters for employees with attribute-based section requirements.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- support_requested (bool)
- normally_remote (bool)
- cross_city_move (bool)
- company_equipment (bool)

## Workflow
[reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]

1. If `support_requested` is true, write section "e" with relocation contact and deadline fields
2. If `normally_remote` is true, write section "f" with access slot fields
3. If `cross_city_move` is true and `support_requested` is false, write section "d" with move details
4. If `company_equipment` is false, write section "c" with equipment request fields

## Verification
Confirm:
1. Conditional sections e, f, d, or c appear exactly once when their respective attributes are true
2. No duplicate sections exist in the draft

## Constraints / Guardrails
- Conditional sections must appear only when their attributes are true
- No section may appear more than once
- Attribute dependencies must follow the documented rules

## Output
Onboarding letter with conditional sections based on employee attributes
