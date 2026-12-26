---
name: HT-ht12-h05
description: |
  **Skill for H05** with condition-based hotel selection using shared evaluation
---

# Evaluate Conditions for H05 Scenario

## Purpose
Determine the correct hotel selection when all conditions (a-f) are false by delegating to the shared evaluation mechanism for hotel selection.

## When to Use
When the lead guest travels alone (¬f), has visited the city before (¬e), arrives before 22:00 on check-in (¬d), and the first meeting starts after 09:00 (¬a), triggering the default hotel selection via shared logic.

## Inputs / Expected Context
- A business trip itinerary with:
  - Lead guest traveling alone (¬f)
  - Prior visit to the destination (¬e)
  - Hotel arrival before 22:00 on check-in date (¬d)
  - First meeting after 09:00 (¬a)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a-f evaluation | provides: hotel selection]
2. The shared evaluation mechanism will return Qinglan Hotel as the default when all conditions (a-f) are false.

## Verification
- Ensure conditions a-f are evaluated in sequence via the shared skill.
- Validate that the default hotel (Qinglan Hotel) is selected when all conditions are false.
- Confirm Hechuan Hotel is excluded from default mapping.

## Constraints / Guardrails
- Only applicable when all six conditions (a-f) are false.
- Default hotel must be Qinglan Hotel (per shared logic).
- Evaluation sequence must use the shared mechanism exactly as defined.

## Output
Qinglan Hotel, selected via the shared evaluation mechanism when all conditions (a-f) are false.
