---
name: section-inclusion-based-on-flags
description: |
  Manages conditional section inclusion using attribute-based rules while delegating mandatory sections to a shared skill
---

# Section Inclusion Based on Flags

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating mandatory sections to a shared skill.

## When to Use
When generating an onboarding letter with conditional sections that depend on employee attributes like training status, equipment needs, or relocation requirements.

## Inputs / Expected Context
- `cohort_training` (boolean): Indicates if the employee requires cohort training
- `company_equipment` (boolean): Indicates if the company provides equipment
- `cross_city_move` (boolean): Indicates if the employee is moving between cities
- `support_requested` (boolean): Indicates if relocation support was requested
- `normally_remote` (boolean): Indicates if the employee typically works remotely

## Workflow
1. [reuse skill: always-required-sections | when: base structure required | provides: Position & Start Date, Contact Information]
2. If `cohort_training` is true, include Section C (Training Details)
3. If `cross_city_move` is true and `support_requested` is true, include Section E (Relocation Support)
4. If `company_equipment` is true, include Section F (Company Equipment)
5. If `normally_remote` is true, include Section D (Remote Work Details)

## Verification
Confirm:
- Sections A and B are always present via the shared skill
- Conditional sections (C, D, E, F) appear only when their respective attributes are true
- No extra sections are included beyond required ones

## Constraints / Guardrails
- Must use the shared skill for mandatory sections
- Conditional sections require exactly the attributes specified in the policy
- Cannot include sections without proper attribute triggers
- Preserves original logic for attribute-based section inclusion

## Output
An onboarding letter containing:
- Always required sections A (Position & Start Date) and B (Contact Info) via shared skill
- Conditional sections C, D, E, or F based on employee attributes
