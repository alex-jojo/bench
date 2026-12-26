---
name: multi-select-ol12-r18
description: |
  Onboarding letter rules with reused mandatory sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing mandatory sections from a shared skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes affecting section inclusion.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- Flags indicating relocation, remote work, and training status

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. Include Section "f" (Access Slot) if cross_city_move is true and normally_remote is false
3. Include Section "d" (Relocation Support) if cross_city_move is true and support_requested is true
4. Include Section "c" (Training Session) if cohort_training is true and normally_remote is false

## Verification
Confirm:
- Sections a/b are included via reuse with correct fields
- Conditional sections (f/d/c) appear only when their respective flags are met
- No duplicate sections are present

## Constraints / Guardrails
- Must preserve original conditional logic for non-mandatory sections
- Reused sections cannot be modified
- Attribute values must match reference data exactly

## Output
An onboarding letter containing mandatory sections and conditionally included sections based on employee attributes
