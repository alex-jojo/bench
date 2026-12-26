---
name: multi-select-ol06-r15
description: |
  Onboarding Letter Section Inclusion Rules with Shared Sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections must be included in an onboarding letter based on employee attributes

## When to Use
When preparing an onboarding letter for an employee with defined attributes

## Inputs / Expected Context
- Employee's position and start date
- Contact name and email address
- Flags: cross_city_move, support_requested, normally_remote, cohort_training, company_equipment

## Workflow
[reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]

1. Always include section "a" (Position & Start Date) with correct fields
2. Always include section "b" (Contact Information) with correct fields
3. Include section "e" (Relocation Contact & Deadline) if cross_city_move or support_requested is true
4. Include section "f" (Access Slot) if normally_remote is true
5. Include section "d" (Handover Method & Date) if handover_method or handover_date are present
6. Exclude section "c" (Training Details) when cohort_training is false
7. Exclude section "g" (Benefit Name) when benefit_name is not explicitly requested

## Verification
Confirm:
- Sections a and b are present with correct fields
- Conditional sections (e, f, d) are included based on attributes
- No duplicate sections are included
- Required fields for all sections are properly populated

## Constraints / Guardrails
- Must include sections a and b in every letter
- Conditional sections must follow exact attribute triggers
- No duplicate sections allowed in the final draft
- Cannot include sections without proper attribute triggers

## Output
A complete onboarding letter containing:
- Section a (Position & Start Date) with position and start date fields
- Section b (Contact Information) with contact name and email fields
- Conditional sections e, f, d based on employee attributes
