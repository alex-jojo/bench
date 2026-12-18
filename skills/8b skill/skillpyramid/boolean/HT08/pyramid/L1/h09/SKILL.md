---
name: ht-ht08-h09
description: |
  Selects Qinglan Hotel when condition `a` (meeting before 09:00 next day) is true, delegating condition evaluation to a standardized workflow.
---

# HT-ht08-h09: Qinglan Hotel (Condition a)

## Purpose
Selects **Qinglan Hotel** when condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, using a standardized condition evaluation workflow.

## When to Use
- When condition `a` is explicitly met
- When prioritizing early morning meetings over other conditions
- As part of a broader hotel selection workflow

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition `a`)
- Intercity transportation type (condition `b`)
- Booking duration (condition `c`)
- Arrival time relative to check-in date (condition `d`)
- Lead guest's visit history (condition `e`)
- Group size (condition `f`)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition a is true | provides: first true condition]
2. If condition `a` is true, select **Qinglan Hotel**
3. If condition `a` is false, defer to the broader condition evaluation workflow

## Verification
- Confirm Qinglan Hotel is selected when `a` is true
- Validate fallback to condition-evaluation-workflow when `a` is false
- Ensure no direct condition checks are performed locally

## Constraints / Guardrails
- Only applies when condition `a` is explicitly met
- Does not handle other conditions (`b`, `c`, etc.)
- Assumes condition-evaluation-workflow handles sequential checks
- No overlap with other hotel-specific conditions

## Output
- **Qinglan Hotel** when condition `a` is true
- Delegates to condition-evaluation-workflow when `a` is false
