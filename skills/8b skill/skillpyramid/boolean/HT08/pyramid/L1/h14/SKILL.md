---
name: ht-ht08-h14
description: |
  Selects Songting Hotel when condition a is met via condition-evaluation-workflow
---

# HT-ht08-h14 - Condition-based Hotel Selection

## Purpose
Selects **Songting Hotel** when condition **a** (a meeting starts strictly before 09:00 on the morning after check-in) is true, using the condition-evaluation-workflow.

## When to Use
- When evaluating itineraries with early morning meetings (before 09:00 next day)
- When delegating condition evaluation to a shared process

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Intercity transportation type (condition b)
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Lead guest's visit history (condition e)
- Group size (condition f)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a→b→c are evaluated | provides: first true condition's hotel selection]
2. Return the result of the condition-evaluation-workflow

## Verification
- Confirm the condition-evaluation-workflow is called for condition evaluation
- Validate **Songting Hotel** is selected when condition **a** is true
- Ensure fallback logic is used when no conditions are met

## Constraints / Guardrails
- Relies on condition-evaluation-workflow for condition evaluation
- Assumes condition **a** maps to **Songting Hotel** as per historical examples
- Does not handle hotel selection for other conditions (b, c, d, e, f)
- Requires the condition-evaluation-workflow to be correctly implemented

## Output
- **Songting Hotel** when condition **a** is true
- Default fallback hotel when no conditions are met
