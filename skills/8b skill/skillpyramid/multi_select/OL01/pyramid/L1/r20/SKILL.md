---
name: multi-select-ol01-r20-revised
description: |
  Includes mandatory onboarding sections and conditional access slot for remote employees
---

# Multi-Select OL01 R20 Revised

## Purpose
Generates onboarding letters with mandatory sections for all employees and adds conditional access slot information for remote workers.

## When to Use
- When creating onboarding letters for employees with `normally_remote`: true
- As a specialized skill for remote employee onboarding

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- Access slot information from reference data (when normally_remote is true)

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always required | provides: position & start date, contact details]
2. If `normally_remote` is true:
   - Include Section "f" (access slot) with the `access_slot` field from reference data
   - Verify `access_slot` matches reference value exactly

## Verification
- Confirm sections "a" and "b" are included via reuse reference with correct fields
- Validate section "f" contains accurate `access_slot` when `normally_remote` is true
- Ensure no duplicate sections are added

## Constraints / Guardrails
- Always include sections "a" and "b" through reuse reference
- `access_slot` must match reference data exactly
- Do not modify mandatory sections from the referenced skill
- Only add section "f" when `normally_remote` is explicitly true

## Output
- Onboarding letter with mandatory sections "a" and "b" from referenced skill
- Conditional section "f" containing correct access slot information for remote employees
