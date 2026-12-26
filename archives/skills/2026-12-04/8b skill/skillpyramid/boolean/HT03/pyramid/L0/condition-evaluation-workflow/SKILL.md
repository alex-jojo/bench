---
name: condition-evaluation-workflow
description: |
  Evaluates conditions a → c → d → e → f in priority order to select the contract hotel based on the first true condition
---

# Condition Evaluation Workflow

## Purpose
Determines the contract hotel by sequentially evaluating conditions a (meeting time), c (trip duration), d (arrival time), e (first visit), and f (party size) in that priority order. Selects the hotel associated with the first true condition, defaulting to Qinglan Hotel if all conditions are false.

## When to Use
- When selecting a contract hotel based on trip itinerary details
- When conditions a, c, d, e, and f need to be evaluated in priority order
- When the first true condition determines the hotel selection

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
1. Check if condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true
2. If `a` is true, select the hotel mapped to condition `a`
3. If `a` is false, check condition `c` (booking covers at least three consecutive nights)
4. If `c` is true, select the hotel mapped to condition `c`
5. If `c` is false, check condition `d` (arrival at or after 22:00 on check-in date)
6. If `d` is true, select the hotel mapped to condition `d`
7. If `d` is false, check condition `e` (first visit to destination city)
8. If `e` is true, select the hotel mapped to condition `e`
9. If `e` is false, check condition `f` (at least two people on the trip)
10. If `f` is true, select the hotel mapped to condition `f`
11. If all conditions are false, default to Qinglan Hotel

## Verification
- Confirm the hotel mapped to the first true condition is selected
- Ensure Qinglan Hotel is default when all conditions are false
- Validate that higher-priority conditions (a, c) override lower ones when true

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order (a → c → d → e → f)
- Cannot override confirmed mappings from specific condition rules
- Default applies only when all conditions (a, c, d, e, f) are false
- Must reference condition-specific hotel mappings from implementing skills
