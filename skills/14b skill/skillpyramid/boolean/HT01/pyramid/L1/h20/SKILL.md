---
name: HT-ht01-h20
description: |
  Select Hechuan Hotel when the first true condition from the shared evaluation is d (arrival ≥22:00) and e (first visit) is also true.
---

# Hotel Selection Rule for HT-ht01-h20

## Purpose
Select Hechuan Hotel based on the first true condition identified by the shared condition evaluation framework.

## When to Use
When the shared condition evaluation returns d (arrival ≥22:00) as the first true condition and e (first visit) is also true.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: business trip itinerary | provides: first true condition]
2. If the first true condition is d (arrival ≥22:00) and e (first visit) is also true, select Hechuan Hotel
3. If no conditions match, use default hotel selection logic

## Verification
- Confirm the shared evaluation returns d as the first true condition
- Validate that e is also true when d is selected
- Ensure Hechuan Hotel is selected only under these combined conditions

## Constraints / Guardrails
- Only applies when d is the first true condition and e is true
- Does not handle hotel selection for other condition combinations
- Requires explicit definition of all six facts (a-f)

## Output
Hechuan Hotel when d is the first true condition and e is true
