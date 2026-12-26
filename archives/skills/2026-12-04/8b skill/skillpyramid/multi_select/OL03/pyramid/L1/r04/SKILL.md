---
name: multi-select-ol03-r04
description: |
  Conditional Section Inclusion Based on Employee Attributes
---

# Conditional Section Inclusion Based on Employee Attributes

## Purpose
Includes relocation-related sections (D, E) and remote access section (F) based on employee attributes while reusing foundational sections (A, B)

## When to Use
When generating an onboarding letter for an employee with specific attributes requiring conditional sections

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, normally_remote
- Reference material with exact field values for conditional sections

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]
1. Write Section A (Position & Start Date) and B (Contact Info) via reuse
2. Evaluate attributes to determine additional sections:
   - Write Section D (Relocation Details) if cross_city_move is true
   - Write Section E (Relocation Support) if support_requested is true
   - Write Section F (Access Slot) if normally_remote is true
3. Ensure field values match reference exactly for all written sections

## Verification
Confirm:
- Sections A and B are present via reuse
- Sections D, E, and/or F are included based on attribute values
- All field values match reference material exactly

## Constraints / Guardrails
- Must delegate sections A/B to position-start-date-contact-info
- Sections D/E/F depend on specific attribute combinations
- Field values must match reference exactly for conditional sections
- No duplicate sections allowed
- Reuse reference must be used for foundational sections

## Output
Onboarding letter containing mandatory position/start date and contact information sections (A/B) plus conditional sections (D/E/F) based on employee attributes
