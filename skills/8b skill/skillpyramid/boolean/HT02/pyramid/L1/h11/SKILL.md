---
name: ht-ht02-h11
description: |
  Selects Yunbo Hotel when condition b (train intercity leg) is true and other conditions are false
---

# Hotel Selection for Condition b

## Purpose
Selects Yunbo Hotel when the lead guest arrives via train (condition b) and no other conditions apply.

## When to Use
- When evaluating hotel selection for trips with train intercity leg
- When conditions a, c, d, e, f are all false

## Inputs / Expected Context
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Other conditions (a, c, d, e, f) must be false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: checking condition order | provides: a→b→c priority]
2. Verify the priority result is "b" (indicating condition b is the first true condition)
3. Select Yunbo Hotel as the mapped option for condition b

## Verification
- Confirm condition b is true and all others are false
- Validate hotel selection matches Yunbo Hotel for this scenario

## Constraints / Guardrails
- Must use the shared condition-evaluation-priority workflow
- Only applicable when condition b is the first true condition
- Hotel mapping is fixed to Yunbo Hotel for this specific case

## Output
Yunbo Hotel selection when condition b is the first true condition
