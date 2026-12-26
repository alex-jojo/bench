---
name: HT-ht07-h04
description: |
  Select hotel based on condition d (arrival after 22:00) and c (booking duration) with reuse of default Qinglan Hotel logic.
---

# Hotel Selection for Late Arrival with Short Stay

## Purpose
Determine the correct hotel selection when the lead guest arrives after 22:00 on the check-in date (d = true) and the booking covers fewer than three consecutive nights (c = false).

## When to Use
This skill applies when:
- Condition d is true (arrival after 22:00 on check-in date)
- Condition c is false (booking duration < 3 nights)
- Condition a (early meeting) is also true but overridden by d

## Inputs / Expected Context
- Verification that d is true (arrival after 22:00)
- Confirmation that c is false (booking duration < 3 nights)
- Historical data showing d takes precedence over a in this scenario

## Workflow
1. Confirm d is true (arrival after 22:00 on check-in date)
2. Verify c is false (booking duration < 3 nights)
3. [reuse skill: default-qinglan-hotel-selection | when: all six conditions (a-f) explicitly false | provides: fallback hotel selection]
4. Select hotel corresponding to condition d (overrides a) based on historical data

## Verification
- Ensure d is true and c is false
- Confirm selection aligns with historical data where d > a
- Validate default Qinglan Hotel logic is referenced correctly

## Constraints / Guardrails
- Only applicable when d is true and c is false
- Does not apply if c is true (3+ nights)
- Requires explicit verification of condition hierarchy

## Output
Hotel corresponding to condition d (arrival after 22:00) is selected, with default Qinglan Hotel logic referenced for fallback scenarios.
