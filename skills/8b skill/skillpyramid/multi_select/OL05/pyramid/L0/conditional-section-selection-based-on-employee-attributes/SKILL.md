---
name: conditional-section-selection-based-on-employee-attributes
description: |
  Selects onboarding sections using fact-based conditional logic, excluding sections without explicit policy alignment.
---

# Conditional Section Selection Based on Employee Attributes

## Purpose
Determines required onboarding sections by evaluating employee attributes and company policies through conditional logic.

## When to Use
When assigning onboarding sections for a new employee based on their attributes and company equipment policies.

## Inputs / Expected Context
- `cohort_training` (boolean): Indicates if the employee attends cohort training.
- `company_equipment` (boolean): Indicates if the company provides equipment.
- `support_requested` (boolean): Indicates if the employee requested relocation support.
- `normally_remote` (boolean): Indicates if the employee usually works remotely.
- `cross_city_move` (boolean): Indicates if the employee is moving from another city.

## Workflow
1. **Always include:** `a` (Appointment) as a mandatory baseline.
2. **Conditionally include:**  
   - `c` (Training schedule) if `cohort_training` is true.  
   - `d` (Equipment handover) if `company_equipment` is true.  
   - `e` (Relocation support) if `support_requested` is true.  
   - `f` (Remote access) if `normally_remote` is false.  
3. **Exclude:** `x` (Referral award) and `y` (Anniversary benefit) due to lack of explicit policy conditions.  
4. **Validate:** Ensure no sections are included without clear policy alignment to the evaluated facts.

## Verification
Confirm sections match the evaluated attributes and company policies. Validate that excluded sections (x, y) are not included unless explicitly justified.

## Constraints / Guardrails
- Only include sections explicitly tied to policy conditions.  
- Exclude sections without clear policy alignment.  
- Ensure no conflicting rules are applied.  

## Output
A list of required onboarding sections based on the evaluated employee attributes and company policies.
