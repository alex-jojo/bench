---
name: multi-select-ol01-r02
description: |
  Manages relocation-specific onboarding sections by reusing mandatory base sections from position-start-date-contact-details
---

# Multi-Select OL01 R02

## Purpose
Handles relocation-specific sections in onboarding letters for cross-city moves while reusing mandatory base sections from a shared skill.

## When to Use
- When generating onboarding letters for employees with `cross_city_move` true
- When relocation support is not requested (`support_requested` false)

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- Relocation contact details (if applicable)
- Handover details (if applicable)

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: position & start date, contact details]
2. If `cross_city_move` is true:
   a. Include Section "r" (Relocation Contact & Deadline) with `relocation_contact` and `relocation_deadline`
   b. Include Section "d" (Handover Details) with `handover_method` and `handover_date`
3. Include Section "f" (Access Slot) with `access_slot` field
4. Exclude Section "x" (Referral Code) as `support_requested` is false

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate relocation-specific sections "r" and "d" are present when `cross_city_move` is true
- Ensure Section "f" contains correct `access_slot` value
- Confirm Section "x" is omitted when `support_requested` is false

## Constraints / Guardrails
- Always reuse mandatory sections from position-start-date-contact-details
- Only include relocation-specific sections when `cross_city_move` is true
- Maintain exact field values from reference data
- Do not include Section "x" unless `support_requested` is true

## Output
- Onboarding letter with mandatory base sections and relocation-specific details for cross-city moves
