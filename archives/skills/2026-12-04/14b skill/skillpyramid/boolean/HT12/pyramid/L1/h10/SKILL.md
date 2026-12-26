---
name: HT-ht12-h10
description: |
  Select hotel based on condition a (early meeting) with fallback to shared evaluation logic
---

# Hotel Selection for Instance H10

## Purpose
Determine the correct contract hotel for business trips by delegating condition evaluation to standardized logic and applying instance-specific condition-to-hotel mappings.

## When to Use
When processing a business trip itinerary for Instance H10, after verifying the six conditions (a-f) and their truth values.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Condition-to-hotel mappings specific to Instance H10:
  - a → Songting Hotel
  - b → Yunbo Hotel
  - c → Hechuan Hotel
  - d → Qinglan Hotel
  - e → Yunbo Hotel
  - f → Hechuan Hotel
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. The shared evaluation logic will apply the instance-specific condition-to-hotel mappings and return the selected hotel label.

## Verification
Confirm that the standardized-condition-evaluation logic correctly applies the instance-specific condition-to-hotel mappings and follows the strict a→b→c→d→e→f evaluation order. Validate that the output matches the expected hotel for the given conditions.

## Constraints / Guardrails
- Only applies to Instance H10 with its specific condition-to-hotel mappings
- Requires explicit definition of all six condition-to-hotel mappings in Inputs
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value, following Instance H10's specific mappings.
