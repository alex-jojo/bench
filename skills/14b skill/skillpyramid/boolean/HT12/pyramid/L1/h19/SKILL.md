---
name: HT-ht12-h19
description: |
  Select Songting Hotel based on condition c (3+ nights) via standardized condition evaluation workflow.
---

# Hotel Selection for HT-ht12-h19

## Purpose
Determine the contract hotel by delegating condition evaluation to a standardized workflow, with Songting Hotel selected when condition c is true.

## When to Use
When evaluating a business trip itinerary for HT-ht12-h19, after gathering all six conditions (a-f) and their truth values.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined condition-to-hotel mapping: c → Songting Hotel
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: all conditions a-f evaluated | provides: hotel label]
2. The standardized evaluation process will automatically select Songting Hotel if condition c (3+ consecutive nights) is true, following the a→b→c→d→e→f priority order.

## Verification
Confirm that the standardized evaluation process correctly identifies condition c as true (3+ nights) and selects Songting Hotel. Validate that the evaluation order a→b→c→d→e→f is followed and that the predefined mapping for condition c is applied.

## Constraints / Guardrails
- Assumes condition c (3+ nights) maps to Songting Hotel in the standardized process
- Does not handle actual hotel booking or validation of travel details
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the standardized evaluation process, with Songting selected when condition c is true.
