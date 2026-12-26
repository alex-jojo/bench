---
name: multi-select-ol03-r09
description: |
  Onboarding letter with conditional section inclusion based on employee attributes
---

# Onboarding Letter with Conditional Sections

## Purpose
Generates an onboarding letter containing mandatory sections and conditionally adds relocation details based on employee attributes.

## When to Use
When creating an onboarding letter for an employee with known attributes (cross_city_move, support_requested, etc.).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- cross_city_move (boolean)
- support_requested (boolean)

## Workflow
[reuse skill: position-start-date-contact-info | when: always required | provides: position/start date and contact info]
1. If `cross_city_move: true` and `support_requested: false`, write Section D (Handover Details)

## Verification
Confirm:
- Sections A and B are present via reuse reference
- Section D is included when `cross_city_move: true` and `support_requested: false`
- No duplicate sections

## Constraints / Guardrails
- Must delegate sections A/B to position-start-date-contact-info
- Section D only when cross_city_move is true and support_requested is false
- No other conditional sections implemented

## Output
A complete onboarding letter with mandatory sections and conditional relocation details
