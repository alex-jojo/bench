---
name: multi-select-ol03-r18
description: |
  Applies rule-based section selection for support-requested employees
---

# Rule-Based Section Selection for Support-Requested Employees

## Purpose
Determine required onboarding sections when an employee has requested relocation support, using a shared rule engine.

## When to Use
When processing onboarding work orders where `support_requested` is true.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: support_requested=true | provides: required section mappings]
2. Confirm that the rule engine's output includes section **a (Appointment)** as required by policy
3. Verify that sections **x (Referral award)** and **y (Anniversary benefit)** are not included unless explicitly mandated by additional policy rules (currently unconfirmed)

## Verification
Ensure that the draft includes only sections mandated by the rule engine and that no sections are added without explicit policy justification.

## Constraints / Guardrails
- Only include sections explicitly required by the rule engine
- Do not assume additional sections (like x/y) are required unless validated by policy
- Always cross-check with the shared rule engine's output

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) as determined by the rule engine
