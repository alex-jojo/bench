---
name: condition-evaluation-priority
description: |
  Enforces strict a → b → c condition-checking order for hotel selection
---

# Condition Priority Enforcement

## Purpose
Enforces strict priority order for evaluating hotel selection conditions: a > b > c

## When to Use
When determining hotel selection based on trip itinerary conditions with prioritized condition-checking

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition priority enforcement | provides: a > b > c evaluation order]
2. Evaluate condition a first - if true, use associated hotel
3. If a is false, evaluate condition b - if true, use associated hotel
4. If b is false, evaluate condition c - if true, use associated hotel
5. If all three are false, use default hotel selection

## Verification
Confirm hotel selection matches the first true condition in the a → b → c priority sequence

## Constraints / Guardrails
- Strict priority order: a > b > c
- Only first true condition determines outcome
- Does not include hotel-specific mappings

## Output
Condition evaluation result determining hotel selection priority
