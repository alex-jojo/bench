---
name: multi-select-ol12-r13
description: |
  Onboarding Section Selection with Mandatory Appointment
---

# Onboarding Section Selection with Mandatory Appointment

## Purpose
Selects onboarding sections based on employee attributes, ensuring the Appointment (a) section is always included through a reusable component.

## When to Use
- When initiating onboarding for an employee with `cross_city_move = true`, `support_requested = true`, `normally_remote = true`, and `company_equipment = true`

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `normally_remote`, `company_equipment`
- No explicit exclusion criteria for section 'a' (none defined in policy)

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
1. Automatically adds section 'a' (Appointment) to the onboarding draft
2. Add section **b (Onboarding contact)** to the draft
3. Add section **c (Training schedule)** if `cohort_training = true`
4. Add section **x (Referral award)** if `referral_context = true`
5. Add section **y (Anniversary benefit)** if `anniversary_eligibility = true`
6. Validate inclusion through system checks
7. Proceed to evaluate other conditionally required sections

## Verification
- Confirm section **a (Appointment)** is present via the reusable component
- Ensure sections **b, c, x, y** align with policy triggers
- Validate no policy exceptions override mandatory sections

## Constraints / Guardrails
- Cannot exclude section **a (Appointment)** under any documented policy
- Other sections depend on explicit attribute triggers
- Must use the reusable component for **a** before evaluating conditional sections

## Output
- Sections **a (Appointment)**, **b (Onboarding contact)**, **c (Training schedule)**, **x (Referral award)**, and **y (Anniversary benefit)** added to the onboarding draft
