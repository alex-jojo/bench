---
name: ht-ht11-h08
description: |
  Selects hotel based on train arrival condition when earlier conditions are false
---

# Hotel Selection for Train Arrival

## Purpose
Chooses the appropriate hotel when condition b (train arrival) is true and no earlier conditions (a, c) are met.

## When to Use
- When the lead guest arrives by train (condition b is true)
- When condition a (meeting before 09:00) is false
- When conditions c (three nights) are not satisfied

## Inputs / Expected Context
- Trip itinerary details including intercity transport type
- Meeting schedule relative to check-in date
- Stay duration and arrival timing
- Group composition (single traveler vs. multiple)

## Workflow
1. Verify condition a (meeting before 09:00) is false
2. Confirm condition b (train arrival) is true
3. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: prioritized hotel selection]
4. Use the first true condition's mapped hotel from the evaluation logic output

## Verification
- Confirm condition a is explicitly false
- Validate condition b is true
- Ensure hotel selection aligns with the first true condition from the evaluation logic

## Constraints / Guardrails
- Only applicable when condition a is false
- Requires condition b to be true for activation
- Cannot override the evaluation logic's prioritization

## Output
Hotel name determined by the first true condition in the evaluation sequence
