---
name: section-inclusion-based-on-fact-conditions
description: |
  Determines required sections based on employee attributes and policy rules
---

# Section Inclusion Based on Fact Conditions

## Purpose
Identifies which onboarding sections are required based on employee attributes and company policies.

## When to Use
When determining which sections (a, c, d, e, f, x, y) to include in an onboarding work order.

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, normally_remote, support_requested, company_equipment
- Work order requiring onboarding sections

## Workflow
[reuse skill: appointment-scheduling | when: new employee starts | provides: appointment scheduling]
1. Confirm "a (Appointment)" is required as a mandatory section
2. Evaluate "c (Training schedule)" inclusion based on cohort_training status
3. Check "e (Relocation support)" requirement when support_requested is true
4. Determine "d (Equipment handover)" exclusion when company_equipment is false
5. Include "f (Remote access)" when normally_remote is true
6. Consider "x (Referral award)" and "y (Anniversary benefit)" as optional based on additional criteria

## Verification
- Check the work order draft contains required sections
- Confirm section exclusions align with company_equipment status
- Validate appointment scheduling is handled by the dedicated skill

## Constraints / Guardrails
- Must follow policy rules for section inclusion/exclusion
- Cannot override mandatory sections like "a"
- Requires accurate employee attribute data for proper evaluation
