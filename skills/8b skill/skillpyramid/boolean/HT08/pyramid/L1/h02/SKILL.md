---
name: ht-ht08-h02
description: |
  Selects Songting Hotel when condition a (early meeting) is true via condition-evaluation-workflow
---

# HT-ht08-h02: Condition a Hotel Selection

## Purpose
Selects **Songting Hotel** when condition **a** (a meeting starts strictly before 09:00 on the day after check-in) is true, using the condition-evaluation-workflow.

## When to Use
- When condition **a** is explicitly met in the trip itinerary
- When the condition-evaluation-workflow is required for sequential condition checking

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition a is true | provides: hotel selection]
2. If condition **a** is true, apply **Songting Hotel** as the result of the evaluation process
3. If condition **a** is false, delegate to other condition-specific skills for further evaluation

## Verification
- Confirm the reuse reference to `condition-evaluation-workflow` is present
- Validate **Songting Hotel** is selected when condition **a** is true
- Ensure the workflow handles condition **a** as the first priority

## Constraints / Guardrails
- Only applies when condition **a** is explicitly met
- Relies on the condition-evaluation-workflow for full logic
- Does not handle other conditions (b, c, d, e, f) directly
- Assumes the workflow correctly maps condition **a** to **Songting Hotel**

## Output
- **Songting Hotel** when condition **a** is true
- Delegates to other skills for alternative condition evaluations
