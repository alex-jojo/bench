---
name: HT-ht07-h11
description: |
  Determines the contract hotel based on the lead guest's intercity travel mode and meeting time, delegating to specialized rules when applicable.
---

# HT-ht07-h11: Hotel Selection Based on Travel Mode and Meeting Time

## Purpose
Selects the appropriate hotel based on the lead guest's intercity travel mode and meeting time, delegating to specialized rules when applicable.

## When to Use
When the lead guest's final intercity leg is a train (b = true) and the first true condition among a, b, c, d, e, f is evaluated.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Condition b: Final intercity leg is a train (true for train, false for bus, flight, car)
- Condition c: Three-night stay
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on trip

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: condition a-f are evaluated | provides: first true condition result]
2. If the first true condition is a, [reuse skill: songting-hotel-on-meeting-time | when: a is true | provides: Songting Hotel]
3. If the first true condition is b, determine hotel based on train condition.
4. If the first true condition is c, select hotel based on three-night stay.
5. If the first true condition is d, select hotel based on arrival time.
6. If the first true condition is e, select hotel based on first visit.
7. If the first true condition is f, select hotel based on group size.
8. If all conditions are false, default to "Qinglan Hotel".

## Verification
- Confirm meeting time is strictly before 09:00 when condition a is true
- Ensure condition evaluation order is preserved
- Validate hotel selection aligns with the first true condition
- Check that reuse reference is correctly applied when condition a is true

## Constraints / Guardrails
- Only applies when condition a is true and not overridden by other conditions
- Preserves original condition evaluation order
- Does not conflict with other condition-based hotel selections
- Assumes other conditions (b, c, d, e, f) are evaluated in order when condition a is false

## Output
"Songting Hotel" (when condition a is true) or "Qinglan Hotel" (default)
