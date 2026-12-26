---
name: multi-select-ol06-r20
description: |
  Includes conditional sections for onboarding letters based on employee attributes
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Adds conditional sections to the essential onboarding letter template based on employee attributes.

## When to Use
When preparing an onboarding letter for an employee with specific attributes affecting section inclusion.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- `support_requested` flag
- `normally_remote` flag

## Workflow
1. [reuse skill: core-employee-details | when: employee details available | provides: position, start date, contact name, email]
2. Include **section e** (Relocation Contact, Deadline) if `support_requested` is true.
3. Include **section f** (Access Slot) if `normally_remote` is false.

## Verification
Confirm **section a** and **section b** are present with correct field values from core-employee-details. Verify **section e** and **section f** are included based on `support_requested` and `normally_remote` values respectively. Duplicates invalidate the draft.

## Constraints / Guardrails
- Sections must be included exactly once
- Conditional sections depend on specified attributes
- Must not omit essential sections under any circumstances

## Output
A complete onboarding letter containing essential and conditional sections with accurate employee information
