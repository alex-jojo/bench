---
name: HT-ht08-h03
description: |
  Excludes Songting Hotel when condition `a` is true, delegating to condition-a-hotel-selector for prioritization
---

# HT-ht08-h03: Condition A Hotel Exclusion

## Purpose
Excludes Songting Hotel when condition `a` (meeting before 09:00) is true, while delegating hotel selection logic to the shared `condition-a-hotel-selector` skill.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order
- Access to the shared `condition-a-hotel-selector` skill for prioritization

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition `a` is strictly true | provides: prioritized hotel selection for condition `a`]
2. If condition `a` is true, exclude Songting Hotel from consideration
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm Songting Hotel is excluded when condition `a` is true
- Validate hotel selection aligns with `condition-a-hotel-selector` prioritization
- Ensure default hotel (Hechuan) is used when all conditions are false

## Constraints / Guardrails
- Cannot override condition `a` exclusions if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Cannot reimplement condition-specific overrides (e.g., train arrival exclusions)

## Output
- Hotel selection based on the first true condition in the evaluation sequence
