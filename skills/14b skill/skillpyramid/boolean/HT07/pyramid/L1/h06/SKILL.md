---
name: ht-ht07-h06
description: |
  Select Songting Hotel when e (first visit) and f (≥2 travelers) are true, with fallback to Qinglan Hotel when conditions fail.
---

# Hotel Selection for First-Time Visitors

## Purpose
Select Songting Hotel for first-time visitors with multi-person trips, using default logic when conditions fail.

## When to Use
Triggered when e (first visit) and f (≥2 travelers) are both true. Falls back to default hotel selection when conditions a, b, c are false.

## Inputs / Expected Context
- Evaluation status of conditions e, f, a, b, c
- Travel party size and visit status
- Hotel selection process context

## Workflow
1. Check if e (first visit) and f (≥2 travelers) are both true
2. If true, select Songting Hotel
3. If false, evaluate other conditions (b for train arrivals)
4. If no conditions apply, [reuse skill: default-hotel-selection | provides: Qinglan Hotel selection]

## Verification
- Confirm e and f are true for Songting selection
- Validate default hotel selection only when a, b, c are explicitly false
- Ensure no higher-priority conditions (d, e, f) override the default

## Constraints / Guardrails
- Only applies to first-time visitors with ≥2 travelers
- Default logic only triggers when no other conditions are met
- Requires explicit evaluation of all ordered conditions

## Output
Songting Hotel selection when e and f are true, or Qinglan Hotel as fallback when conditions fail
