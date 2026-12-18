---
name: HT-ht11-h07
description: |
  Selects Yunbo Hotel as default when conditions a, b, c are false and d is true, leveraging shared condition evaluation logic
---

# Hotel Selection for Yunbo Hotel Default

## Purpose
Selects Yunbo Hotel as the default option under specific condition combinations, using shared condition evaluation logic.

## When to Use
When conditions a (meeting before 09:00), b (train intercity arrival), and c (three consecutive nights) are all false, and condition d (arrival after 22:00 cutoff) is true.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Reuse of shared condition evaluation order

## Workflow
[reuse skill: condition-evaluation-order | when: selecting hotel | provides: strict condition checking sequence]
1. If condition `a` is true → select hotel per a's criteria
2. Else if condition `b` is true → select hotel per b's criteria
3. Else if condition `c` is true → select hotel per c's criteria
4. Else if condition `d` is true → select **Yunbo Hotel** as default
5. Else → select hotel per default criteria

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence, with Yunbo Hotel as default when all conditions a-c are false and d is true.

## Constraints / Guardrails
- Must follow the shared condition evaluation order (a → b → c)
- Default selection only applies when all three conditions are false
- Requires proper condition d evaluation as part of the sequence

## Output
**Yunbo Hotel** when conditions a, b, c are false and d is true
