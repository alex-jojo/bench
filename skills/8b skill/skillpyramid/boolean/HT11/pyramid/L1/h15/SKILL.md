---
name: HT-ht11-h15
description: |
  Selects Hechuan Hotel when condition a is true
---

# Hotel Selection for Condition a

## Purpose
Selects **Hechuan Hotel** when condition `a` (meeting before 09:00 on the day after check-in) is true.

## When to Use
When the trip itinerary satisfies condition `a` and no higher-priority conditions are met.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking conditions | provides: a → b → c priority]
2. Check if condition `a` (meeting before 09:00) is true
3. If true, select **Hechuan Hotel** (ID H15)

## Verification
Confirm the hotel selection aligns with condition `a` being the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Only applies when condition `a` is true and higher-priority conditions are false
- Does not override the strict evaluation order defined in `condition-evaluation-order`

## Output
**Hechuan Hotel** (ID H15) when condition `a` is true
