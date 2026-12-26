---
name: multi-select-ol03-r01
description: |
  Provisional Skill for Section Selection using Rule Engine
---

# Provisional Skill for Section Selection

## Purpose
Delegate onboarding section selection to the section-selection-rule-engine, ensuring compliance with fixed policy rules while maintaining auditability of section inclusion decisions.

## When to Use
During onboarding work order processing when selecting required sections from the catalog, particularly when verifying policy alignment with section selections.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: processing onboarding work order | provides: array of required section IDs]
2. Validate that the returned sections include "a" (Appointment) as required by policy
3. Confirm no sections are included without explicit policy justification from the rule engine

## Verification
Cross-check the rule engine's output against the five defined employee facts to ensure:
- Section "a" is always included
- Sections "e", "d", "c", and "f" are only included when their corresponding facts are true
- No sections are added without explicit policy linkage

## Constraints / Guardrails
- Must explicitly verify rule engine output against policy documentation
- Cannot assume section requirements based on section names alone
- Must reject any sections not explicitly mandated by the rule engine

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) that have been validated against policy rules through the rule engine's execution
