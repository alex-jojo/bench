---
name: onboarding-letter-section-inclusion-based-on-employee-attributes
description: |
  Determines required onboarding letter sections based on employee attributes and reference data, ensuring each section is included exactly once with correct fields.
---

# Onboarding Letter Section Inclusion Based on Employee Attributes

## Purpose
Provides a high-level framework for evaluating employee attributes to include/exclude onboarding letter sections, ensuring compliance with policy and reference data.

## When to Use
When determining which sections of the onboarding letter to include based on employee attributes (e.g., cohort_training, cross_city_move, support_requested) and reference catalog requirements.

## Inputs / Expected Context
- Employee attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment)
- Reference catalog sections and fields
- Work order data for section values

## Workflow
1. Evaluate employee attributes against catalog inclusion rules.  
2. Include sections explicitly required by attributes (e.g., training for cohort_training = true, relocation for support_requested = true).  
3. Exclude sections not mandated by attributes or reference data.  
4. Ensure each required section is included exactly once with correct field values from the work order.  
5. Validate that all included sections align with the reference catalog and policy constraints.

## Verification
- All required sections are included once with correct fields.  
- Unneeded sections are excluded.  
- Section inclusion/ exclusion aligns with attribute values and reference data.

## Constraints / Guardrails
- No duplicates; each required section must appear exactly once.  
- Field values must match the work order and reference catalog.  
- Policy rules take precedence over ambiguous or untested alternatives.  

## Output
A structured onboarding letter with exactly one copy of each required section, populated with correct field values based on employee attributes and reference data.
