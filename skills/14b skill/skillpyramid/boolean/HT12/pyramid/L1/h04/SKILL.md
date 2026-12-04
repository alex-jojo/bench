---
name: HT-ht12-h04
description: |
  Determine hotel selection based on condition a (early morning meeting) using standardized evaluation logic with instance-specific mappings.
---

# Hotel Selection for HT-ht12-h04

## Purpose
Delegate hotel selection to the shared condition evaluation logic, applying instance-specific rule that maps condition a → Qinglan Hotel.

## When to Use
When processing a business trip itinerary where condition a (early morning meeting) takes precedence for selecting Qinglan Hotel.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined mapping: condition a → Qinglan Hotel
- Default hotel label (Songting Hotel) as fallback

## Workflow
[reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: standardized condition evaluation]
1. Ensure condition a (early morning meeting) is explicitly set to true in the input context.
2. Provide the predefined condition-to-hotel mapping: {a: "Qinglan Hotel"}.
3. The shared evaluation logic will sequentially check conditions a→b→c→d→e→f and select the first true condition's mapped hotel.

## Verification
Confirm that the shared evaluation logic correctly identifies condition a as true and maps it to Qinglan Hotel, overriding other conditions per the defined priority order.

## Constraints / Guardrails
- This skill assumes condition a is explicitly true in the input context
- The shared evaluation logic must be used for all condition checks
- Default hotel (Songting) is only used if all conditions are false

## Output
The hotel label determined by the shared evaluation logic, which for this instance will be Qinglan Hotel when condition a is true.
