---
name: multi-select-ol03-r11
description: |
  Onboarding section selection using rule-based engine
---

# Onboarding Section Selection

## Purpose
Select required onboarding sections by delegating to the section-selection-rule-engine skill, which applies policy-defined rules to employee facts.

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
1. [reuse skill: section-selection-rule-engine | when: processing onboarding work order | provides: required section IDs]
2. Verify the returned section array matches policy requirements:
   - Contains section 'a' (Appointment) as required by policy
   - Contains only sections explicitly mandated by the rule engine
   - Excludes sections not justified by employee facts

## Verification
Confirm the rule engine's output contains only policy-mandated sections for the employee's facts, with no unsupported inclusions like 'x' or 'y'.

## Constraints / Guardrails
- Must use the rule engine's output exclusively
- Never include sections not explicitly mandated by the rule engine
- Always validate against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) that must be added to the onboarding draft
