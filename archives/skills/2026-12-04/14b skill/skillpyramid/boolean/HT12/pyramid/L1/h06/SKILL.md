---
name: HT-ht12-h06
description: |
  Determine hotel label for instance H06 using standardized condition evaluation
---

# Hotel Selection for Instance H06

## Purpose
Select the correct contract hotel for this business trip using predefined condition-to-hotel mappings and sequential evaluation logic.

## When to Use
When processing the H06 business trip itinerary and determining the appropriate contract hotel based on the six conditions (a-f).

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Condition-to-hotel mappings specific to this instance:
  - a → Songting Hotel
  - e → Yunbo Hotel
  - f → Hechuan Hotel
  - Default → Qinglan Hotel
- [reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: standardized condition evaluation]

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: standardized condition evaluation]

## Verification
Confirm the evaluation strictly follows the a→b→c→d→e→f order and stops at the first true condition. Validate that the selected hotel matches the instance-specific mapping for the triggered condition.

## Constraints / Guardrails
- This skill assumes the predefined condition-to-hotel mappings are accurate for this instance
- Does not handle actual hotel booking or validation of travel details
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value.
