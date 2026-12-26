---
name: HT-ht09-h13
description: |
  **Skill:** Uses the shared logic of evaluating the first true condition (a-f) to determine the hotel selection, delegating to the canonical condition-evaluator skill.
---

# HT-ht09-h13: Hotel Selection with Condition Prioritization

## Purpose
Applies the shared logic of evaluating conditions a-f in order to select the appropriate hotel, delegating to the canonical condition-evaluator skill.

## When to Use
- When hotel selection depends on prioritized condition checks
- When the first true condition among a-f determines the hotel
- When the canonical condition-evaluator skill is available

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
The skill delegates to the canonical condition-evaluator skill, which checks conditions a-f in order. The first true condition determines the hotel, with the default applied if no conditions are true.

## Verification
- Confirm the canonical skill is correctly invoked
- Verify the first true condition is evaluated in order
- Ensure the hotel selection matches the condition's rule or default

## Constraints / Guardrails
- Conditions must be checked in the specified order (a-f)
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
