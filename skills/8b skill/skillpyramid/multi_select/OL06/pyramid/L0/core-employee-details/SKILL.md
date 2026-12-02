---
name: core-employee-details
description: |
  Provides mandatory position, start date, and contact information for all onboarding letters
---

# Core Employee Details

## Purpose
Delivers essential position, start date, and contact information required for every onboarding letter

## When to Use
When preparing an onboarding letter for any employee, regardless of their attributes

## Inputs / Expected Context
- Employee's position and start date
- Contact name and email address

## Workflow
1. Always include section "a" (Position & Start Date) with correct fields
2. Always include section "b" (Contact Information) with correct fields
3. Ensure sections a and b are included exactly once in the draft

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
