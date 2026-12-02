---
name: multi-select-ol06-r12
description: |
  Includes conditional onboarding sections while reusing essential core sections from a shared skill
---

# Multi-Select OL06 R12: Onboarding Letter Section Inclusion Rules

## Purpose
Includes conditional sections for onboarding letters while delegating foundational sections to a shared skill.

## When to Use
When preparing an onboarding letter with conditional sections for relocation, remote access, and task-specific requirements.

## Inputs / Expected Context
- Employee's position and start date (handled by shared skill)
- Employee's contact name and email address (handled by shared skill)
- `cross_city_move` flag for relocation requirements
- `normally_remote` flag for remote access requirements
- `support_requested` flag for relocation support
- `company_equipment` flag for equipment provision
- `cohort_training` flag for training requirements

## Workflow
1. [reuse skill: core-employee-details | when: preparing core employee details | provides: position/start date and contact info]
2. If `cross_city_move` is true, include **section e** with `relocation_contact` and `relocation_deadline`
3. If `normally_remote` is true, include **section f** with `access_slot`
4. Ensure no duplicates of conditional sections in the draft

## Verification
Confirm shared sections are included exactly once and conditional sections are present when required. Duplicates invalidate the draft.

## Constraints / Guardrails
- Shared sections must be included exactly once
- Conditional sections must follow their respective rules
- No logic for sections a/b beyond delegating to shared skill

## Output
A complete onboarding letter with core employee details and conditional sections as required by employee attributes
