---
name: multi-select-ol12-r04
description: |
  Section Inclusion Based on Attributes with Reused Mandatory Sections
---

# Section Inclusion Based on Attributes

## Purpose
Determines which sections to include in the onboarding letter based on employee attributes, reusing mandatory sections from a shared skill.

## When to Use
When generating an onboarding letter with conditional section inclusion based on employee attributes.

## Inputs / Expected Context
- Employee's position and start date (handled by reused skill)
- Employee's contact name and email address (handled by reused skill)
- Employee's attributes: cross_city_move, normally_remote, support_requested
- Reference data for conditional sections

## Workflow
1. [reuse skill: always-required-sections | when: onboarding letter generated | provides: Position & Start Date, Contact Info]
2. If `cross_city_move` is true, include Section "d" (Relocation Details) with relocation contact and deadline
3. If `normally_remote` is true, include Section "e" (Handover Details) with handover method and date
4. If `normally_remote` is true, include Section "f" (Access Slot) with correct access slot date
5. If `support_requested` is true, include additional relocation support details

## Verification
- Confirm mandatory sections (a/b) are included via reuse
- Validate conditional sections (d/e/f) are present when their attributes are true
- Ensure section "f" uses the correct access slot date from reference data

## Constraints / Guardrails
- Mandatory sections must always be included via reuse
- Conditional sections follow exact attribute-based rules
- Section "f" date must match reference data exactly

## Output
Onboarding letter containing mandatory sections (a/b) and conditional sections (d/e/f) based on employee attributes
