---
name: HT-ht09-h11
description: |
  Selects Songting Hotel when condition a (early meeting) is true, delegating condition evaluation to a shared logic.
---

# HT-ht09-h11

## Purpose
Selects Songting Hotel when the lead guest's first meeting starts strictly before 09:00 on the morning after check-in, using a shared condition evaluation mechanism.

## When to Use
- When condition a (early meeting) is true
- When evaluating hotel selection with condition prioritization
- When delegating condition checks to a shared logic

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition]
2. If the first true condition is a (meeting before 09:00), select Songting Hotel
3. If the first true condition is b (train arrival), select Yunbo Hotel
4. If the first true condition is c (≥3 nights), select Hechuan Hotel
5. If the first true condition is d (arrival ≥22:00), select Qinglan Hotel
6. If the first true condition is e (first visit), select Yunbo Hotel
7. If no conditions are true, use default hotel (Qinglan Hotel)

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
