---
name: always-required-sections
description: |
  Provides mandatory Position & Start Date (Section A) and Contact Information (Section B) for all onboarding letters
---

# Always Required Sections

## Purpose
Provides the foundational sections required in every onboarding letter: Position & Start Date (Section A) and Contact Information (Section B).

## When to Use
Whenever an onboarding letter is generated for any employee, regardless of their attributes.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. Include Section A with the employee's position and start date
3. Include Section B with the employee's contact name and email address

## Verification
Confirm both sections are present with correct field values matching the reference data.

## Constraints / Guardrails
- These sections are always required; no conditional logic applies
- Must include exactly the fields specified for each section

## Output
A complete onboarding letter containing the mandatory Position & Start Date and Contact Information sections.
