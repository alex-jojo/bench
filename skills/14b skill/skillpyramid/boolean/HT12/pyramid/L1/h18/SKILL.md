---
name: HT-ht12-h18
description: |
  Select Qinglan Hotel when the first true condition in the evaluation sequence is a (early meeting), c (three nights), or d (late arrival), using shared evaluation.
---

# Hotel Selection for Late Arrival and Early Meeting with Three Nights

## Purpose
Select **Qinglan Hotel** when the first true condition in the evaluation sequence is a (early meeting), c (three-night stay), or d (late arrival), using the shared condition evaluation framework.

## When to Use
When the itinerary includes a late arrival (d = true), a three-night stay (c = true), and an early meeting (a = true), as seen in trajectory H18.

## Inputs / Expected Context
- Business trip itinerary with:
  - Meeting time after check-in (condition a)
  - Hotel arrival time (condition d)
  - Booking duration (condition c)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a, c, or d are true | provides: hotel selection]
2. Confirm that the shared evaluation process identifies the first true condition as a, c, or d.
3. The shared evaluation will select **Qinglan Hotel** when the first true condition is a, c, or d.

## Verification
- Validate that the shared skill evaluates conditions in the correct order (a → b → c → d → e → f).
- Confirm that **Qinglan Hotel** is selected when the first true condition is a, c, or d.
- Ensure that **Hechuan Hotel** is excluded in this scenario.

## Constraints / Guardrails
- Only applicable when the first true condition is a, c, or d.
- Does not apply if the first true condition is b, e, or f.
- Assumes the shared skill correctly prioritizes conditions in the specified sequence.

## Output
**Qinglan Hotel** when the first true condition in the evaluation sequence is a, c, or d; otherwise, defer to the shared evaluation process.
