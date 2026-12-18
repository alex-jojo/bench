---
name: HT-ht11-h02
description: |
  Selects Qinglan Hotel when condition d (arrival at or after 22:00 on check-in date) is true, following the strict a → b → c evaluation order.
---

# Hotel Selection for Condition d

## Purpose
Selects Qinglan Hotel when arrival time meets condition d, after verifying the a → b → c condition evaluation order.

## When to Use
When the arrival time is at or after 22:00 on the check-in date (condition d is true) and all prior conditions (a, b, c) are false.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Confirmed that conditions a, b, and c are false
- Condition d is true (arrival time ≥ 22:00 on check-in date)

## Workflow
1. [reuse skill: condition-evaluation-order | when: check a, b, c | provides: first true condition]
2. If conditions a, b, and c are all false:
   3. Check condition d (arrival time ≥ 22:00)
   4. If d is true, select Qinglan Hotel

## Verification
Confirm that conditions a, b, and c are explicitly false, and d is true before selecting Qinglan Hotel.

## Constraints / Guardrails
- Requires prior confirmation that a, b, and c are false
- Only applies when d is true
- Must follow the a → b → c evaluation sequence

## Output
"Qinglan Hotel" when condition d is true and conditions a, b, and c are false
