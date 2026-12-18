---
name: condition-evaluation-workflow
description: |
  Evaluates conditions a → b → c in sequence and applies the first true condition, defaulting to the fallback option if all are false.
---

# Condition Evaluation Workflow

## Purpose
Determines the correct hotel selection by evaluating conditions a (early meeting), b (train arrival), and c (three consecutive nights) in sequence, applying the first true condition. If all are false, the default fallback is used.

## When to Use
- When selecting a hotel based on trip conditions
- When conditions a, b, c, or their negations are explicitly met
- When the default fallback is required

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. Check if condition **a** (meeting before 09:00 next day) is true
2. If **a** is true, apply its associated hotel selection
3. If **a** is false, check if **b** (train arrival) is true
4. If **b** is true, apply its associated hotel selection
5. If **b** is false, check if **c** (three consecutive nights) is true
6. If **c** is true, apply its associated hotel selection
7. If **a**, **b**, and **c** are all false, use the default fallback hotel

## Verification
- Confirm the first true condition is applied
- Validate the default is used when all conditions are false
- Ensure conditions are evaluated in the correct order (a → b → c)

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- Default fallback only applies when all three conditions are false
- Does not handle hotel-specific mappings; delegates to other skills for hotel selection
- Assumes conditions are mutually exclusive when multiple are true

## Output
- The first true condition's associated hotel selection
- The default fallback hotel if all conditions are false
