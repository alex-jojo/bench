---
name: section-selection-rule-engine
description: |
  Maps employee facts to required onboarding sections using policy-defined rules
---

# Section Selection Rule Engine

## Purpose
Apply fixed policy rules to determine which onboarding sections are required based on employee attributes like relocation status, equipment issuance, and training needs.

## When to Use
During onboarding work order processing when selecting required sections from the catalog.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
[reuse skill: section-selection-rule-engine | when: policy rule evaluation | provides: section selection logic]
1. Check if `support_requested` is true → require section e (Relocation support)
2. Check if `company_equipment` is true → require section d (Equipment handover)
3. Check if `cohort_training` is true → require section c (Training schedule)
4. Check if `normally_remote` is true → require section f (Remote access)
5. Always include section a (Appointment) as per policy
6. Exclude sections not explicitly required by the above rules

## Verification
Confirm that all required sections are included based on the employee's facts and that no sections are added without explicit policy justification.

## Constraints / Guardrails
- Never assume section requirements based on section names alone
- Only include sections explicitly mandated by the policy rules
- Always verify against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) that must be added to the onboarding draft
