---
name: HT-ht09-h17
description: |
  Determines the contract hotel based on the first true condition among a-f, delegating condition evaluation to a shared skill.
---

# HT-ht09-h17

## Purpose
Selects the contract hotel by evaluating conditions a-f in priority order, delegating condition checks to a shared skill.

## When to Use
- When determining hotel selection based on trip conditions
- When conditions a-f need to be checked in priority order
- When the first true condition dictates the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: evaluating hotel selection | provides: first true condition]
2. If the first true condition is **a** (meeting before 09:00 on check-in day +1), select **Yunbo Hotel**.
3. If the first true condition is **b** (train arrival), select the hotel based on condition b's rule.
4. If the first true condition is **c** (≥3 nights), select the hotel based on condition c's rule.
5. If the first true condition is **d** (arrival ≥22:00), select the hotel based on condition d's rule.
6. If the first true condition is **e** (first visit), select the hotel based on condition e's rule.
7. If no conditions are true, use the default hotel.

## Verification
- Confirm the first true condition is correctly identified
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
