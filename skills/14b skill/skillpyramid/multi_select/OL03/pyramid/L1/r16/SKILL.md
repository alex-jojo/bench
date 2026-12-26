---
name: multi-select-ol03-r16
description: |
  Uses rule-based section selection to determine onboarding requirements
---

# Provisional Skill Using Rule Engine

## Purpose
Determine required onboarding sections by applying the section-selection-rule-engine to employee facts

## When to Use
During onboarding work order processing when selecting required sections from the catalog

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: processing onboarding work order | provides: required section IDs]
2. Verify the draft contains section a (Appointment) as mandated by policy
3. Confirm sections c (Training schedule) and f (Remote access) are included when normally_remote is true
4. Ensure section d (Equipment handover) is included when company_equipment is true

## Verification
Check that the draft matches the output of the section-selection-rule-engine and includes:
- Section a unconditionally
- Section c when normally_remote is true
- Section d when company_equipment is true
- Section f when normally_remote is true

## Constraints / Guardrails
- Only include sections explicitly mandated by the rule engine
- Never assume section requirements based on section names alone
- Verify all inclusions against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "c", "d", "f"]) that must be added to the onboarding draft
