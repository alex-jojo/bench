---
name: ht-ht08-h11
description: |
  Selects Hechuan Hotel when condition b (train arrival) is true, leveraging the standardized condition evaluation workflow.
---

# Hotel Selection for Train Arrival

## Purpose
Selects **Hechuan Hotel** when the lead guest arrives by train (condition b = true), using the standardized condition evaluation workflow.

## When to Use
- When the lead guest's intercity transport is a train (condition b = true)
- As part of the hotel selection workflow after condition evaluation

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (train)
- Condition evaluation results from the shared process

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition b is true | provides: hotel selection]
2. If condition b is true, select **Hechuan Hotel** as the result of the evaluation process

## Verification
- Confirm the reuse reference is triggered for train arrivals
- Validate Hechuan Hotel selection when condition b is true
- Ensure no direct condition checks are performed independently

## Constraints / Guardrails
- Relies on the condition-evaluation-workflow to handle condition ordering
- Only applies when condition b is explicitly true
- Does not override results from higher-priority conditions (a, c)

## Output
- **Hechuan Hotel** when condition b is true
- Delegates to condition-evaluation-workflow for full condition validation
