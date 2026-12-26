---
name: multi-select-ol03-r20
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

# Section Selection Based on Onboarding Facts

## Purpose
Delegate section selection to the rule engine while validating policy compliance for this specific case

## When to Use
During onboarding work order processing when verifying section requirements for case R20

## Inputs / Expected Context
- Employee facts: 
  - support_requested: true
  - cross_city_move: [untested]
  - company_equipment: true
  - normally_remote: false
  - cohort_training: false

## Workflow
1. [reuse skill: section-selection-rule-engine | when: processing onboarding facts | provides: required section mapping]
2. Validate output contains required sections e (Relocation support) and d (Equipment handover)
3. Confirm output excludes sections f (Remote access) and x (Referral award)
4. Verify section a (Appointment) is not included unless explicitly mandated by policy

## Verification
Confirm that the rule engine's output matches the required sections for this case (e and d) and excludes invalid sections (f, x, a)

## Constraints / Guardrails
- Only use rule engine output for section selection
- Never assume section requirements based on section names alone
- Always verify against the five defined employee facts

## Output
Array of required section IDs (e.g., ["e", "d"]) that must be added to the onboarding draft
