---
name: condition-evaluation-hotel-selection
description: |
  Abstract skill defining the priority-based condition evaluation framework for hotel selection
---

# Hotel Selection via Condition Priority

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## When to Use
- When evaluating business trip itineraries with specific arrival/booking conditions
- When conditions a (early meeting), b (train arrival), c (consecutive nights) need priority evaluation
- When determining hotel selection from a set of options based on condition precedence

## Inputs / Expected Context
- Trip itinerary with check-in date/time, meeting schedule, and travel method
- Lead guest's travel details (intercity leg, prior visits, group size)
- Booking duration and arrival timing relative to cutoffs (22:00)

## Workflow
1. Evaluate conditions in strict order: a → b → c
2. Select hotel associated with the first true condition
3. If all a, b, c are false, evaluate remaining conditions (d, e, f) to determine default
4. Return hotel corresponding to the first true condition or default

## Verification
- Confirm condition evaluation order matches the required sequence
- Validate hotel selection against the first true condition's mapping
- Ensure default is only used when all primary conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in the fixed order (a, b, c)
- First true condition overrides subsequent conditions
- Default selection depends on untested factors (d, e, f) when primary conditions fail
- Condition mappings to hotels are skill-specific and not standardized

## Output
- Selected hotel from the set: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
