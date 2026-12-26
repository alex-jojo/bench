---
name: HT-ht12-h16
description: |
  **Skill:**
---

Delegate hotel selection to shared condition evaluation, with **Songting Hotel** as the fallback when condition **a** is true.

# Evaluate Conditions for HT-ht12-h16 Hotel Selection

## Purpose
Trigger the shared condition-evaluation process to determine hotel selection, with **Songting Hotel** as the fallback when condition **a** is true in the evaluation sequence.

## When to Use
When processing a business trip itinerary where:
- The first meeting occurs strictly before 09:00 on the day after check-in (condition **a** is true)
- Arrival time is at or after 22:00 on check-in date (condition **d**)
- Booking duration covers at least three consecutive nights (condition **c**)

## Inputs / Expected Context
- A business trip itinerary with:
  - Meeting time after check-in (condition **a**)
  - Hotel arrival time (condition **d**)
  - Booking duration (condition **c**)
  - Lead guest's first visit status (condition **e**)
  - Number of travelers (condition **f**)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: condition a is true | provides: hotel selection based on first true condition]
2. The shared evaluation process will select **Songting Hotel** when condition **a** is true, regardless of other conditions.

## Verification
- Confirm the shared skill evaluates conditions in the exact order **a → b → c → d → e → f**.
- Validate that **Songting Hotel** is selected when **a** is true, even if **d** or **c** are also true.
- Ensure the default hotel (**Qinglan Hotel**) is only used if all conditions are false.

## Constraints / Guardrails
- The shared skill's evaluation order must not be modified.
- This skill's logic is only valid for itineraries matching its specific input context.
- The fallback to **Qinglan Hotel** applies only when none of the conditions are met.

## Output
**Songting Hotel** (when condition **a** is true) or the default **Qinglan Hotel** (if all conditions are false).
