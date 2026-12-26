---
name: onboarding-essential-sections
description: |
  Provides core employee details required for all onboarding letters by reusing core-employee-details
---

# Onboarding Essential Sections

## Purpose
Delivers mandatory position, start date, and contact information for every onboarding letter through reuse of core-employee-details

## When to Use
When preparing an onboarding letter for any employee, regardless of their attributes

## Inputs / Expected Context
- Employee's position and start date
- Contact name and email address

## Workflow
[reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]
1. Ensure core-employee-details skill is properly executed
2. Verify sections a (Position & Start Date) and b (Contact Information) are included exactly once in the draft
3. Confirm required fields for sections a and b are properly populated

## Verification
Confirm:
- Sections a and b are present with correct fields
- No duplicate sections are included
- Required fields for sections a and b are properly populated

## Constraints / Guardrails
- Must be included exactly once in every onboarding letter
- Cannot be conditionally excluded based on any employee attributes
- No duplicate sections allowed in the final draft

## Output
A complete onboarding letter containing:
- Section a (Position & Start Date) with position and start date fields
- Section b (Contact Information) with contact name and email fields
