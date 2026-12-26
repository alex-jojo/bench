---
name: multi-select-ol12-r15
description: |
  Onboarding Letter Section Inclusion Rules with Reused Mandatory Sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing mandatory sections for all employees.

## When to Use
When generating an onboarding letter for an employee with specific attributes affecting section inclusion.

## Inputs / Expected Context
- Employee's position, start date, contact information
- Attributes: support_requested, start_date, normally_remote, cross_city_move, company_equipment, cohort_training

## Workflow
[reuse skill: always-required-sections | when: any employee | provides: Position & Start Date, Contact Info]

1. **Section "e" (Relocation Contact & Deadline):** Required if `support_requested` is true  
   - Include relocation contact details and deadline when support is requested

2. **Section "f" (Access Slot):** Required if `start_date` is provided  
   - Include access slot information when a start date is specified

## Verification
Confirm mandatory sections are included via reuse and conditional sections match attribute values.

## Constraints / Guardrails
- Must retain attribute-based conditional logic for non-mandatory sections
- Cannot modify the structure or content of the reused mandatory sections

## Output
Onboarding letter containing all required sections based on employee attributes, with foundational sections reused from a shared skill.
