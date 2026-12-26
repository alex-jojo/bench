---
name: HT-ht01-h09
description: |
  Selects Qinglan Hotel when the first true condition is three consecutive nights (c) and the lead guest's intercity leg is a train (b).
---

# Hotel Selection Rule for Three Consecutive Nights and Train Travel

## Purpose
Select Qinglan Hotel if the first true condition from the ordered evaluation is three consecutive nights (c) and the lead guest's travel includes a train leg (b).

## When to Use
When the evaluated condition sequence identifies three consecutive nights (c) as the first true condition and the lead guest's intercity leg is a train (b).

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)
- Truth value of condition b (train travel) available in input context

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: evaluating condition priority | provides: first true condition]
2. If the first true condition is **c (three consecutive nights)** and **b (train travel)** is also true in input context, select **Qinglan Hotel**
3. If no conditions apply, use the default hotel selection (not needed in this case)

## Verification
- Confirm the evaluated condition is **c (three consecutive nights)**
- Validate that **b (train travel)** is true in input context
- Ensure Qinglan Hotel is selected when both conditions are met

## Constraints / Guardrails
- Only applies when **c** is the first true condition in the priority order
- Requires **b (train)** to be explicitly true in input context
- Does not handle other hotel selection rules or conditions

## Output
Qinglan Hotel when conditions **c** and **b** are both true, with **c** being the first true condition in the priority order
