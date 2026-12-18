---
name: HT-ht10-h16
description: |
  Determine hotel selection when condition a (early meeting) is true, with Qinglan Hotel ruled out
---

# Hotel Selection for Early Meeting Condition

## Purpose
Identify the correct hotel when condition a (meeting before 09:00 on check-in day) is true, while excluding Qinglan Hotel based on feedback.

## When to Use
When evaluating hotel options for a trip where a meeting occurs strictly before 09:00 on the day after check-in, and Qinglan Hotel has been invalidated for this scenario.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in (confirmed true)
- Feedback: "Qinglan Hotel" was incorrect for this case
- Condition b: Train intercity leg (true, but overridden by condition a)
- Condition c: Three consecutive nights (status unknown)

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a, b, c are checked | provides: first true condition]
2. Confirm condition a is true (meeting at 08:30) and prioritize its hotel mapping
3. Exclude Qinglan Hotel based on feedback, selecting from remaining options (Songting, Yunbo, Hechuan)
4. If condition b or c also true, they do not override condition a's priority

## Verification
Validate that condition a is evaluated first, Qinglan Hotel is excluded, and the correct hotel is selected from remaining options.

## Constraints / Guardrails
- Condition a takes precedence over b and c
- Qinglan Hotel is explicitly invalid for this case
- Does not specify exact hotel mapping beyond exclusion

## Output
Hotel selection from Songting, Yunbo, or Hechuan based on condition a priority
