---
name: condition-evaluation-order
description: |
  Reusable condition-checking sequence prioritizing a → b → c for hotel selection using priority enforcement
---

# Condition Evaluation Order

## Purpose
Sequentially evaluate conditions a, b, and c in that priority order to determine hotel selection by delegating to priority enforcement

## When to Use
When selecting a hotel based on trip itinerary conditions with prioritized condition-checking

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: evaluating condition priority | provides: strict a > b > c order]
2. Use the priority enforcement result to determine hotel selection path

## Verification
Confirm hotel selection matches the first true condition in the a → b → c priority sequence as enforced by the priority skill

## Constraints / Guardrails
- Strict priority order: a > b > c
- Only first true condition determines outcome
- Does not include hotel-specific mappings

## Output
Condition evaluation result determining hotel selection priority
