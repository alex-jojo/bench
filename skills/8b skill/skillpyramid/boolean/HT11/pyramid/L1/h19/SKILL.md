---
name: HT-ht11-h19
description: |
  Determines hotel selection when condition a (meeting before 09:00) is true but Qinglan Hotel is ruled out
---

# Hotel Selection for Condition a Scenario

## Purpose
Selects a hotel when condition a is true but Qinglan Hotel is invalid, using the shared condition evaluation order.

## When to Use
When a trip satisfies condition a (meeting before 09:00) but Qinglan Hotel is excluded, and conditions b and c are also met.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Historical feedback ruling out Qinglan Hotel for condition a scenarios

## Workflow
1. [reuse skill: condition-evaluation-order | when: checking condition sequence | provides: a→b→c priority]
2. Confirm condition a is true (meeting at 08:30)
3. Verify conditions b (high-speed train) and c (three consecutive nights) are also true
4. Since Qinglan Hotel is ruled out, select from remaining options: Songting Hotel, Yunbo Hotel, or Hechuan Hotel
5. Use additional criteria (e.g., default selection) if conditions a-c are exhausted

## Verification
Confirm hotel selection excludes Qinglan Hotel and follows the a→b→c evaluation sequence.

## Constraints / Guardrails
- Must respect the a→b→c evaluation order
- Cannot select Qinglan Hotel for condition a scenarios
- Requires valid condition a trigger (meeting before 09:00)

## Output
Hotel selection from Songting Hotel, Yunbo Hotel, or Hechuan Hotel based on condition evaluation
