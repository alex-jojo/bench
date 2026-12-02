---
name: multi-select-ol06-r16
description: |
  Includes conditional sections for onboarding letters while reusing core employee details from a dedicated skill
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Includes conditional sections d (handover details), e (relocation contact/deadline), and f (access slot) while reusing core employee details from the dedicated skill.

## When to Use
When preparing an onboarding letter with conditional sections d, e, and f, while always including core employee details from the shared skill.

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment
- Reference material containing all section fields

## Workflow
1. [reuse skill: core-employee-details | when: foundational details required | provides: sections a (position/start_date) and b (contact details)]
2. If cross_city_move = true, include sections d and e regardless of support_requested status
3. If normally_remote = false, include section f with access_slot value
4. Exclude sections g (benefit name/referral code) under all conditions

## Verification
Confirm:
- Core sections a and b are included via reuse with correct values
- Conditional sections d, e, and f are present when triggered
- No duplicate sections in the draft

## Constraints / Guardrails
- Core sections (a/b) must always be included via reuse
- Conditional sections follow specified attribute triggers
- No direct dependency on cohort_training or company_equipment for section inclusion
- Must not include excluded sections like g under any circumstances

## Output
A complete onboarding letter with mandatory core sections and conditional sections based on employee attributes
