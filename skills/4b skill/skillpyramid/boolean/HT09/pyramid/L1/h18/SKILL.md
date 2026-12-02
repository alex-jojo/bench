---
name: HT-ht09-h18
description: |
  **Skill:** Uses the evaluate-first-true-condition-for-hotel to determine the hotel based on priority conditions.
---

# HT-ht09-h18

## Purpose
Selects the hotel using the evaluate-first-true-condition-for-hotel skill to check conditions a-f in priority order.

## When to Use
- When determining the hotel based on condition priority
- When conditions a-f need to be evaluated in sequence

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are checked | provides: hotel selection based on first true condition]

## Verification
- Confirm the evaluate-first-true-condition-for-hotel correctly identifies the first true condition
- Verify the hotel selection aligns with the condition's rule
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
