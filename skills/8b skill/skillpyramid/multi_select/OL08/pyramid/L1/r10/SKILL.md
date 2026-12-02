---
name: multi-select-ol08-r10
description: |
  Provisional Skill: Section Inclusion Based on Attributes with Reuse
---

# Provisional Skill: Section Inclusion Based on Attributes with Reuse  

## Purpose
Includes mandatory sections for all employees and conditionally adds attribute-dependent sections during onboarding.

## When to Use
Employee onboarding letters requiring foundational sections and attribute-based conditional sections.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training status
- support_requested status
- normally_remote status

## Workflow
[reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]
1. Call `[reuse skill: always-required-sections | when: employee onboarding | provides: mandatory sections a and b]` to include sections a and b
2. If `cohort_training` is true, add section 'c' with training session and date fields
3. If `support_requested` is true, add section 'e' with relocation contact and deadline fields
4. If `normally_remote` is false, add section 'f' with access slot fields

## Verification
- Confirm sections a and b are included via the shared skill with correct field values
- Validate conditional sections (c, e, f) are added only when their respective attributes are true
- Ensure section 'x' is explicitly excluded

## Constraints / Guardrails
- Only sections a and b may be included via reuse; no direct writing of these sections
- Conditional logic for sections c, e, and f must use exact attribute names
- Section 'x' is explicitly excluded per policy

## Output
Onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes
