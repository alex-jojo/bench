---
name: evaluate-conditions-for-hotel-selection
description: |
  Evaluates business trip conditions in priority order (a > d > e > c > b > f) to identify the first true condition.
---

# Evaluate Conditions for Hotel Selection

## Purpose
Sequentially check conditions (a > d > e > c > b > f) to identify the first true condition that dictates hotel selection logic.

## When to Use
When determining which hotel selection rule to apply based on a business trip itinerary, using the predefined condition priority order.

## Inputs / Expected Context
- A business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)

## Workflow
[reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition identification]
1. Check if condition a (meeting before 09:00) is true
2. If false, check condition d (arrival ≥22:00)
3. If false, check condition e (first visit)
4. If false, check condition c (3+ consecutive nights)
5. If false, check condition b (train travel)
6. If false, check condition f (≥2 travelers)
7. Return the first true condition for hotel rule application

## Verification
- Confirm conditions are evaluated strictly in the specified order
- Validate that the first true condition is correctly identified
- Ensure no conditions are skipped or reordered

## Constraints / Guardrails
- Does not handle hotel selection itself, only condition evaluation
- Requires all six facts (a-f) to be explicitly defined
- Cannot resolve hotel mappings, only identify applicable condition

## Output
The first true condition from the ordered evaluation (a-d-e-c-b-f)
