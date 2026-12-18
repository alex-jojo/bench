---
name: HT-ht11-h06
description: |
  Selects Hechuan Hotel when train arrival and three-night stay conditions are met
---

# Hotel Selection for Train Arrival and Three-Night Stay

## Purpose
Selects Hechuan Hotel when the lead guest arrives by train (b = true) and the stay includes three consecutive nights (c = true).

## When to Use
When evaluating hotel options for a trip where the lead guest arrives by train and the stay spans three consecutive nights.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Condition evaluation order from `condition-evaluation-order`

## Workflow
1. [reuse skill: condition-evaluation-order | when: check conditions | provides: evaluation order]
2. If the first true condition from the evaluation is `b` (train arrival) and `c` (three consecutive nights) is also true:
   - Select **Hechuan Hotel**
3. If conditions a, b, or c are false, follow the default selection process

## Verification
Confirm that Hechuan Hotel is selected only when both `b` and `c` are true after condition evaluation.

## Constraints / Guardrails
- Requires strict adherence to the condition evaluation order
- Cannot override the evaluation sequence or default selection
- Only applies when both `b` and `c` are true

## Output
The selected hotel based on the condition evaluation sequence and specific criteria for train arrival and three-night stays
