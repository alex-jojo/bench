---
name: HT-ht07-h10
description: |
  Select Hechuan Hotel when conditions c (three consecutive nights) and d (arrival at 22:00 or later) are true; otherwise, evaluate remaining conditions and fall back to default Qinglan Hotel selection via reuse.
---

# Hotel Selection Based on Consecutive Nights and Arrival Time

## Purpose
Determine the appropriate hotel selection when conditions c (three consecutive nights) and d (arrival at 22:00 or later) are true, with fallback to default rules if these conditions are false.

## When to Use
This skill is used when evaluating hotel selection for a trip where the stay covers three consecutive nights and the arrival time is at or after 22:00 on the check-in date. If these conditions are false, it delegates to the default hotel selection logic.

## Inputs / Expected Context
- Conditions a-f (as defined in the task structure) must be evaluated in order.
- Observations about the trip's itinerary, including check-in date/time, meeting times, travel modes, and group size.

## Workflow
1. Verify that conditions c (three consecutive nights) and d (arrival at 22:00 or later) are both true.
2. If true, select **Hechuan Hotel**.
3. If false, proceed to evaluate conditions in the order: a → b → e → f.
4. If any of these conditions are true, select the corresponding hotel (e.g., Songting for a, Yunbo for b, etc.).
5. If none of the conditions are true, [reuse skill: default-qinglan-hotel-selection | when: all conditions a-f are false | provides: default Qinglan Hotel selection].

## Verification
- Confirm that conditions c and d are explicitly evaluated first.
- Ensure that fallback to the default skill occurs only when all conditions a-f are false.
- Cross-check historical data to validate hotel selections against known correct labels.

## Constraints / Guardrails
- This skill must not override the evaluation order (a → b → c → default).
- The reuse reference to the default skill is only invoked when all conditions a-f are false.
- Avoid assuming any condition is true unless explicitly verified.

## Output
- **Hechuan Hotel** if conditions c and d are true.
- Hotel selection determined by the default-qinglan-hotel-selection skill if all conditions a-f are false.
