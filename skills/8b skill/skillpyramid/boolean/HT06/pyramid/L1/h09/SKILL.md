---
name: HT-ht06-h09
description: |
  Selects hotel based on condition evaluation using shared logic
---

# Hotel Selection for Instance H09

## Purpose
Determines the required hotel using shared condition evaluation logic with instance-specific context.

## When to Use
When evaluating hotel selection for a business trip where condition a (meeting before 09:00) is true.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Confirmed condition a is true (meeting at 08:30)
- Confirmed condition b is true (high-speed train arrival)
- Confirmed condition e is true (first visit)
- Confirmed condition f is true (two travelers)
- Confirmed condition d is true (arrival at 23:00)
- Confirmed condition c is false (single night stay)

## Workflow
[reuse skill: condition-evaluation | when: conditions a-f are evaluated | provides: first true condition's hotel]
Pass condition facts and hotel options to the condition-evaluation skill to determine the selection. The first true condition from the evaluation sequence dictates the result.

## Verification
Confirm the selected hotel matches the condition-evaluation skill's output for the given conditions.

## Constraints / Guardrails
- Must use the condition-evaluation skill for condition logic
- "Hechuan Hotel" is explicitly ruled out based on feedback
- Condition order (a → b → c → d → e → f) must be preserved

## Output
The hotel selected based on the first true condition from the condition-evaluation skill's output
