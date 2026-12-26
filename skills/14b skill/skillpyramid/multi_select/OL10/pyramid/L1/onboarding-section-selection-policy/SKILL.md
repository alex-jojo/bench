---
name: onboarding-section-selection-policy
description: |
  Select onboarding sections based on employee attributes using conditional logic
---

# Onboarding Section Selection Policy

## Purpose
Define the process for mapping employee attributes to required onboarding sections through conditional logic based on company policy

## When to Use
During onboarding workflow setup when determining which sections (a-y) are required for a new employee based on their attributes

## Inputs / Expected Context
- Employee attributes: cross_city_move, support_requested, company_equipment, cohort_training, normally_remote
- Company policy rules linking attributes to sections
- Reference material defining section requirements

## Workflow
1. Evaluate each employee attribute against policy rules
2. For each applicable rule, add the corresponding section to the draft
3. Verify that each selected section is explicitly required by policy (not assumed based on section name)
4. Ensure no sections are added without policy justification
5. Submit the final draft containing only required sections

## Verification
Confirm that all selected sections are explicitly required by policy rules and that no sections were added without proper justification

## Constraints / Guardrails
- Sections must be selected based on policy rules, not section names
- Each section can depend on one or two specific facts
- No assumptions about section requirements based on names or common expectations
- Must follow the exact policy mapping between facts and sections

## Output
A complete set of required onboarding sections (a-y) selected based on employee attributes and policy rules
