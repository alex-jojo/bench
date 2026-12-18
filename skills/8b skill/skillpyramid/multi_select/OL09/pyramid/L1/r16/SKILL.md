---
name: relocation-support-requirement
description: |
  Determines if relocation support section e is required based on employee's support request
---

# Relocation Support Requirement

## Purpose
Identifies when section **e** ("Relocation support") is required based on employee's relocation request status.

## When to Use
When `support_requested` is true, section **e** must be included in the onboarding work order.

## Inputs / Expected Context
- `support_requested` (boolean): Indicates if the employee has requested relocation support

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "e" (Relocation support) as required when `support_requested = true`.  
Do not include sections "d", "x", or "y" as they lack explicit policy justification in this context.

## Verification
Confirm section "e" is included in the draft when `support_requested` is true.  
Verify section "a" is present via the reuse reference to appointment-onboarding.

## Constraints / Guardrails
- Section "e" is required only when `support_requested = true`
- Sections "d", "x", and "y" must not be included without explicit policy justification
- Must always reuse appointment-onboarding for section "a"

## Output
Section "e" (Relocation support) added to the onboarding work order when relocation support is requested.
