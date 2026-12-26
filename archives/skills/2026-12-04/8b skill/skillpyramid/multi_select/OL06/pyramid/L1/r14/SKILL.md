---
name: multi-select-ol06-r14
description: |
  Skill for preparing onboarding letters with conditional sections based on employee attributes
---

# Multi-Select Onboarding Letter (R14)

## Purpose
Generates onboarding letters with mandatory and conditional sections based on employee attributes and reference data.

## When to Use
When preparing an onboarding letter that requires foundational sections and conditional sections based on employee attributes.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- Employee's cohort_training status
- Employee's support_requested status
- Employee's normally_remote status

## Workflow
1. [reuse skill: core-employee-details | when: employee details required | provides: position, start date, contact info]
2. If `cohort_training` is true, include section 'c' (Training Details)
3. If `support_requested` is true, include section 'e' (Relocation Support)
4. If `normally_remote` is true, include section 'f' (Access Slot)
5. Exclude section 'x' (Referral Code) as it was confirmed unneeded in trajectory R14
6. Ensure no duplicate sections in the draft

## Verification
Confirm:
- Sections a and b are present via reuse with correct fields
- Conditional sections (c, e, f) are included when their attributes are true
- No duplicate sections
- All fields match the work order data

## Constraints / Guardrails
- Must include sections a and b through reuse
- Conditional sections only included when their attributes are true
- No unneeded sections (like 'x') should be included
- Must not omit sections a and b under any circumstances

## Output
A complete onboarding letter with essential sections and conditional sections based on employee attributes, containing accurate employee information
