---
name: multi-select-ol03-r17
description: |
  Onboarding letter with relocation support for cross-city moves
---

# Onboarding Letter with Relocation Support

## Purpose
Generates an onboarding letter containing mandatory foundational sections and optional relocation details when applicable.

## When to Use
When creating an onboarding letter for an employee with a cross-city move (cross_city_move: true).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- Relocation contact information (if applicable)
- Relocation deadline (if applicable)

## Workflow
1. [reuse skill: position-start-date-contact-info | when: any employee | provides: position/start date and contact info]
2. If `cross_city_move` is true:
   - Write Section C (Relocation Contact) with the employee's relocation contact information
   - Write Section D (Relocation Deadline) with the specified deadline

## Verification
Confirm:
- Sections A and B from position-start-date-contact-info are present with correct values
- Sections C and D are included when `cross_city_move` is true with accurate field values

## Constraints / Guardrails
- Must include exactly one copy of sections A and B from position-start-date-contact-info
- Relocation sections (C and D) are conditionally required only when `cross_city_move` is true
- No conditional logic applies to sections A and B

## Output
A complete onboarding letter with mandatory position/start date and contact information sections, plus relocation details when a cross-city move is required
