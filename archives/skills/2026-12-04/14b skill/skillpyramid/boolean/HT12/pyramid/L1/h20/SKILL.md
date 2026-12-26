---
name: HT-ht12-h20
description: |
  Select Songting Hotel based on condition a (early morning meeting) using standardized evaluation logic.
---

# Hotel Selection for HT-ht12-h20

## Purpose
Determine the contract hotel for this trip by delegating to standardized condition evaluation logic with instance-specific condition-to-hotel mapping.

## When to Use
When processing a business trip itinerary where condition a (early morning meeting) may be true, requiring Songting Hotel selection.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Instance-specific condition-to-hotel mapping: a → Songting Hotel
- Default hotel label (Qinglan Hotel) as fallback

## Workflow
[reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: standardized condition evaluation]
1. Delegate condition evaluation to the shared logic, which checks a→b→c→d→e→f in sequence.
2. The shared logic will apply the instance-specific mapping (a → Songting Hotel) if condition a is true.
3. If all conditions are false, the shared logic will apply the default hotel (Qinglan Hotel).

## Verification
Confirm that the shared evaluation logic is used and that Songting Hotel is selected when condition a is true, with fallback to Qinglan Hotel when all conditions are false.

## Constraints / Guardrails
- Only applies when condition a is true or all conditions are false
- Assumes instance-specific mapping (a → Songting Hotel) is correctly configured
- Does not override the default hotel unless all conditions are false

## Output
Songting Hotel if condition a is true, otherwise the default hotel (Qinglan Hotel) when all conditions are false.
