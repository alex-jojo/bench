---
name: ht08-h16
description: |
  Selects hotel based on condition evaluation workflow for early meeting scenario
---

# HT-ht08-h16: Condition Evaluation for Early Meeting Scenario

## Purpose
Selects the appropriate hotel for trips with a meeting scheduled before 09:00 on the day after check-in, delegating condition evaluation to a shared process.

## When to Use
- When a trip has a meeting scheduled before 09:00 on the day after check-in
- When conditions a, b, c, or their negations are explicitly met
- When the default fallback is required for this specific scenario

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
[reuse skill: condition-evaluation-workflow | when: conditions a→b→c evaluation | provides: ordered condition checking]
1. Delegates condition evaluation to the shared process
2. Applies the first true condition's hotel selection
3. Uses default fallback if all conditions are false

## Verification
- Confirm condition evaluation is delegated to shared process
- Validate hotel selection follows condition evaluation order
- Ensure default fallback is used when all conditions are false

## Constraints / Guardrails
- Requires proper condition data for accurate evaluation
- Assumes conditions are mutually exclusive when multiple are true
- Does not handle hotel-specific mappings; relies on shared process

## Output
- Hotel selected based on first true condition (a→b→c)
- Default fallback hotel if all conditions are false
