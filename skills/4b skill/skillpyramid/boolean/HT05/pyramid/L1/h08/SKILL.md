---
name: HT-ht05-h08
description: |
  Selects the contract hotel for a business trip based on predefined conditions, delegating train arrival logic to a specialized skill.
---

# HT-ht05-h08 Hotel Selector

## Purpose
Selects the contract hotel for a business trip based on predefined conditions, delegating train arrival logic to a specialized skill.

## When to Use
When evaluating hotel selection for a business trip itinerary, prioritizing train arrivals (condition b) through a dedicated skill.

## Inputs / Expected Context
- Condition a (meeting time)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival time)
- Condition e (first visit)
- Condition f (multiple travelers)
- Itinerary details including transportation mode

## Workflow
1. Evaluate conditions a, b, c, d, e, f in order of priority
2. If condition b (train arrival) is true:
   [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
3. If condition b is false, evaluate remaining conditions in order
4. Apply default hotel selection if no conditions are met

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches the delegated skill's output
- Ensure condition evaluation order follows the specified priority

## Constraints / Guardrails
- Only applies when condition b is true
- Takes precedence over other conditions when applicable
- Delegates to train-arrival-hechuan skill for train arrivals
- Maintains original condition evaluation order for non-train cases

## Output
Contract hotel selection based on conditions, with train arrivals routed through the specialized skill
