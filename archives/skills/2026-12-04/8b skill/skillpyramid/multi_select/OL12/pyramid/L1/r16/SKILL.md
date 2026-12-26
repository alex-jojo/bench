---
name: multi-select-ol12-r16
description: |
  Onboarding letter rules with attribute-based conditional sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Includes conditional sections based on employee attributes while reusing mandatory foundational sections.

## When to Use
When generating an onboarding letter with attribute-driven conditional elements.

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Reference data for all sections

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `cross_city_move: true`, include Section E (Relocation Contact & Deadline)
3. If `normally_remote: true`, include Section F (Access Slot)
4. If `cohort_training: true` or `company_equipment: true`, include Section D (Training Details)
5. If `cross_city_move: true` or `support_requested: true`, include Section C (Handover Details)

## Verification
Confirm:
- Sections A and B are provided via reused skill with correct fields
- Conditional sections appear only when their attributes are true
- No duplicate sections
- All fields match reference data

## Constraints / Guardrails
- Cannot omit mandatory sections A and B (handled by reused skill)
- Conditional sections must follow exact attribute triggers
- No section can be included without its required fields
- Must preserve attribute-specific logic for all sections

## Output
A complete onboarding letter with mandatory sections and conditionally included elements based on employee attributes
