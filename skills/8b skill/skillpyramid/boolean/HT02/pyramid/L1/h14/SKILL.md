---
name: HT-ht02-h14
description: |
  Selects Hechuan Hotel when the lead guest arrives via train and this condition is prioritized over others
---

# Hotel Selection for Train Arrival

## Purpose
Chooses Hechuan Hotel when the lead guest arrives via train and this condition is prioritized over others.

## When to Use
- When evaluating hotel selection for trips with train intercity leg (b = true)
- When conditions a, b, c, and default must be checked in sequence

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions need ordered evaluation | provides: first true condition]
2. If the first true condition is **b**, select **Hechuan Hotel**
3. If no conditions are true, use default hotel selection

## Verification
- Confirm the first true condition in the ordered list (a → b → c → default)
- Validate hotel selection matches the condition's mapped option (b → Hechuan Hotel)

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → default)
- No condition overrides the priority order
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on the first true condition in the ordered evaluation (Hechuan Hotel for b = true)
