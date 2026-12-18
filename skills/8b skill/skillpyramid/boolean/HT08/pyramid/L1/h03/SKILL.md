---
name: ht-ht08-h03
description: |
  Selects hotel based on trip conditions using standardized evaluation logic
---

# Hotel Selection for HT-ht08-h03

## Purpose
Chooses the correct hotel by evaluating trip conditions through the condition-evaluation-workflow and applying the first true condition's mapping.

## When to Use
- When conditions a (early meeting), b (train arrival), or c (three nights) are met
- When the lead guest's visit history or group size affects selection
- When the default fallback is required for unresolved conditions

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
[reuse skill: condition-evaluation-workflow | when: conditions a → b → c are evaluated | provides: ordered condition checking]

1. Trigger the condition-evaluation-workflow to determine the first true condition
2. When **a = true** (meeting before 09:00 next day):
   - Avoid "Songting Hotel" per feedback
   - Apply mapping for a = true (unresolved, requires further observations)
3. When **b = true** (train arrival) or **d = true** (arrival after 22:00):
   - Consider hotel mapping for train arrivals/late arrivals
4. When **c = true** (three consecutive nights):
   - Apply three-night stay mapping
5. If all conditions are false:
   - Use default fallback hotel (unresolved, requires further observations)

## Verification
- Confirm condition evaluation order matches a → b → c
- Validate "Songting Hotel" is excluded when a = true
- Ensure fallback logic is used when no conditions are met

## Constraints / Guardrails
- Strict adherence to condition evaluation order (a → b → c)
- "Songting Hotel" exclusion for a = true cases
- Does not handle hotel-specific mappings; delegates to shared process
- Assumes conditions are mutually exclusive when multiple are true

## Output
- Hotel selection based on first true condition (a → b → c)
- Default fallback hotel if all conditions are false
