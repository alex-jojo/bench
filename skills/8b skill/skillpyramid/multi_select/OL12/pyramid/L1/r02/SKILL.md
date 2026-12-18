---
name: multi-select-ol12-r02
description: |
  Determines required onboarding sections based on employee attributes while delegating mandatory sections to specialized skills
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Evaluates employee attributes to determine required onboarding sections, delegating mandatory sections to specialized skills.

## When to Use
- When evaluating sections for employees with known attributes
- When policy dependencies require conditional section inclusion

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `normally_remote`, `cohort_training`, `company_equipment`
- No explicit exclusion criteria for sections 'b' or 'a' (untested policy dependencies)

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
1. Validate inclusion through system checks  
2. Evaluate conditional requirements:  
   - If `cross_city_move = true` and `support_requested = true`, add **e (Relocation support)**  
   - If `normally_remote = true`, add **f (Remote access)**  
   - If `cohort_training = true`, add **c (Training schedule)**  
3. Proceed to evaluate other conditionally required sections

## Verification
- Confirm section 'a' is added via the reused skill  
- Ensure conditional sections match attribute values  
- Validate no policy exceptions override mandatory requirements

## Constraints / Guardrails
- Cannot override mandatory section 'a' from reused skill  
- Conditional dependencies may require additional context  
- Must validate all policy links before final submission

## Output
- Sections 'a' (Appointment) via reused skill, and conditionally required sections based on attributes
