---
name: onboarding-section-selection-logic
description: |
  Abstract pattern for selecting onboarding sections using conditional logic based on employee attributes and policy rules
---

# Onboarding Section Selection Logic

## Purpose
Define the overarching framework for mapping employee attributes to required onboarding sections through conditional logic as specified by company policy

## When to Use
During onboarding workflow setup when determining which sections (a-y) are required for a new employee based on their attributes and policy rules

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, company_equipment, cohort_training, normally_remote
- Company policy rules linking attributes to sections
- Reference material defining section requirements

## Workflow
1. Evaluate each employee attribute against defined policy rules
2. Apply conditional logic to determine which sections (a-y) are required based on attribute combinations
3. Add sections to the draft only when explicitly required by policy rules (not assumptions based on section names)
4. Verify that each selected section has a clear policy justification
5. Ensure no sections are added without policy validation
6. Submit the final draft containing only policy-justified sections

## Verification
Confirm all selected sections are explicitly required by policy rules and that no sections were added without proper justification

## Constraints / Guardrails
- Sections must be selected based on explicit policy rules, not section names or common expectations
- Each section can depend on one or two specific facts
- No assumptions about section requirements based on names or common expectations
- Must follow the exact policy mapping between facts and sections

## Output
A complete set of required onboarding sections (a-y) selected based on employee attributes and policy rules through conditional logic
