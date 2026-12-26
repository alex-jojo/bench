---
name: multi-select-ol03-r03
description: |
  Uses rule engine to select onboarding sections for equipment and relocation cases
---

# Rule-Based Section Selection for Equipment/Relocation Cases

## Purpose
Select required onboarding sections when employee facts indicate equipment issuance or relocation support needs, using a shared rule engine.

## When to Use
When processing onboarding work orders with facts about company equipment issuance (company_equipment), relocation support requests (support_requested), cross-city moves (cross_city_move), remote work status (normally_remote), and cohort training attendance (cohort_training).

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: employee facts available | provides: required section IDs]
2. Verify that the rule engine's output includes:
   - Section **d** (Equipment handover) if `company_equipment = true`
   - Section **e** (Relocation support) if `support_requested = true`

## Verification
Confirm that the rule engine's output matches the expected sections based on the employee's facts, and that no sections are added without explicit policy justification.

## Constraints / Guardrails
- Only use sections explicitly required by the rule engine's output
- Never assume section requirements based on section names alone
- Ensure the rule engine is called with complete employee facts

## Output
Array of required section IDs (e.g., ["d", "e"]) derived from the rule engine's processing of employee facts
