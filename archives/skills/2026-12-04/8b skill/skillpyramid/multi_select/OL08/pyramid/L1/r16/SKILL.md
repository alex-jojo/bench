---
name: multi-select-ol08-r16
description: |
  Determines onboarding letter sections based on employee attributes with mandatory foundation reuse
---

# Multi-Select Onboarding Section Rules

## Purpose
Applies attribute-based conditions to include optional sections in an onboarding letter while reusing foundational mandatory sections.

## When to Use
When generating an onboarding letter and needing to conditionally include sections based on employee attributes like training status, remote work, and relocation requests.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: always-required-sections | when: onboarding letter is created | provides: mandatory sections a and b]
1. Write section "c" with training session and date fields if `cohort_training` is true
2. Write section "e" with relocation contact and deadline fields if `support_requested` is true
3. Write section "f" with access slot fields if `normally_remote` is true

## Verification
Confirm:
- Mandatory sections a and b are present via reuse
- Conditional sections c, e, and f appear only when their respective attributes are true
- No duplicate sections or missing required fields

## Constraints / Guardrails
- Always-required sections must be included exactly once through reuse
- Conditional sections must respect their attribute dependencies
- No logic for sections d or g is implemented due to insufficient evidence

## Output
Onboarding letter with mandatory sections a and b, plus conditional sections c, e, and f based on employee attributes
