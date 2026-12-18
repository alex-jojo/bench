---
name: condition-evaluation-process
description: |
  Determines hotel selection by reusing the standardized condition evaluation workflow for sequential condition checking (a→b→c) and fallback logic.
---

# Condition Evaluation Process

## Purpose
Determines the correct hotel selection by reusing the standardized condition evaluation workflow for sequential condition checking (a→b→c) and fallback logic.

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
[reuse skill: condition-evaluation-workflow | when: conditions a→b→c evaluation | provides: sequential condition checking and fallback]

## Verification
- Confirm the first true condition is applied
- Validate the default is used when all conditions are false
- Ensure conditions are evaluated in the correct order (a → b → c)

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- Default fallback only applies when all three conditions are false
- Assumes conditions are mutually exclusive when multiple are true

## Output
- The first true condition's associated hotel selection
- The default fallback hotel if all conditions are false
