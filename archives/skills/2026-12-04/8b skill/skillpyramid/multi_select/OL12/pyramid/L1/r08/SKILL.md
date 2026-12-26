---
name: multi-select-ol12-r08
description: |
  Onboarding Letter Section Inclusion with Conditional Rules
---

# Multi-Select Onboarding Letter Section Inclusion

## Purpose
Generates an onboarding letter with mandatory foundational sections and conditional sections based on employee attributes.

## When to Use
When creating an onboarding letter for an employee with specific attributes that determine additional section requirements.

## Inputs / Expected Context
- Employee's position and start date
- Employee's contact name and email address
- Attributes: support_requested, normally_remote, cross_city_move, company_equipment

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `support_requested` is true, include Section E with relocation contact and deadline
3. If `normally_remote` is true, include Section F with access slot
4. Verify all fields match reference data exactly

## Verification
Confirm:
- Sections A/B are present with correct fields from always-required-sections
- Conditional sections E/F include only when their attributes are true
- All field values match reference data (e.g., `access_slot` must be `2027-06-14 11:00 UTC`)

## Constraints / Guardrails
- Only include sections A/B via the reuse reference
- Conditional sections E/F must use exact reference values
- No other sections may be included without explicit attribute triggers

## Output
A complete onboarding letter containing mandatory Position & Start Date (Section A), Contact Info (Section B), and conditional sections E/F when their attributes are true, with all fields accurately populated.
