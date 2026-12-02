---
name: onboarding-letter-section-inclusion-policy
description: |
  High-level policy for determining required onboarding letter sections based on employee attributes
---

# Onboarding Letter Section Inclusion Policy

## Purpose
A reusable framework for evaluating employee attributes to determine required onboarding letter sections, ensuring compliance with policy constraints and reference data.

## When to Use
- When configuring onboarding letters for new employees
- When determining section inclusion based on attribute combinations
- When validating section inclusion against policy rules and reference data

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, support_requested, normally_remote, company_equipment
- Reference data for section fields
- Policy constraints: section uniqueness, field accuracy, attribute-based inclusion rules

## Workflow
1. **Attribute Evaluation**: Assess each employee attribute (true/false) to determine section inclusion criteria.
2. **Section Inclusion Rules**:
   - Always required: position/start_date (a), contact_name/contact_email (b)
   - Conditional inclusion: training (c) when cohort_training = true, relocation (e) when support_requested = true
   - Exclusion: relocation (e) when cross_city_move = false and support_requested = false
3. **Policy Enforcement**:
   - Include each required section exactly once
   - Verify all fields match reference values
   - Exclude sections not mandated by attributes
4. **Validation**: Confirm section inclusion/exclusion aligns with attribute combinations and policy constraints

## Verification
- Check for duplicate sections (same ID with identical fields)
- Validate all section fields match reference data
- Confirm section inclusion/exclusion matches attribute combinations

## Constraints / Guardrails
- No section may be included more than once
- Field values must exactly match reference data
- Section inclusion depends solely on attribute combinations, not on employee requests
- Policy overrides attribute-based rules when conflicting

## Output
A complete onboarding letter containing exactly the required sections with correct field values, determined by employee attributes and policy constraints
