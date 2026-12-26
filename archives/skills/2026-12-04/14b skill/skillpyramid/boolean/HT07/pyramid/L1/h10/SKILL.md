---
name: HT-ht07-h10
description: |
  Determine correct hotel selection when three-night stay (c = true) and late arrival (d = true) apply, with flight (b = false), prior visit (e = false), and solo traveler (f = false), delegating fallback to default-hotel-selection.
---

# Hotel Selection for Late Arrival with Three-Night Stay

## Purpose
Identify the correct hotel when conditions c (three-night stay) and d (late arrival) are true, but b (train arrival), e (first visit), and f (group travel) are false, using default-hotel-selection as a fallback when conditions a, b, c are all false.

## When to Use
Triggered when:
- c = true (three consecutive nights)
- d = true (arrival at or after 22:00 on check-in date)
- b = false (flight, not train)
- e = false (prior visit to destination)
- f = false (solo traveler)

## Inputs / Expected Context
- Evaluation status of conditions a, b, c, d, e, f
- Hotel selection process has evaluated conditions in order (a → b → c → d → e → f)
- Feedback indicates Yunbo Hotel is incorrect for this scenario

## Workflow
1. Confirm c (three-night stay) and d (late arrival) are true
2. Verify b (train arrival), e (first visit), and f (group travel) are false
3. Evaluate ordered conditions a, b, c, d, e, f in sequence
4. If no conditions are met (a, b, c all false), [reuse skill: default-hotel-selection | when: fallback selection | provides: Qinglan Hotel]
5. For this scenario, the first true condition (c or d) maps to a hotel other than Yunbo

## Verification
Check that:
- Conditions c and d are explicitly true
- Conditions b, e, and f are explicitly false
- Feedback confirms Yunbo Hotel is incorrect for this configuration
- Fallback to Qinglan Hotel occurs only when a, b, c are all false

## Constraints / Guardrails
- Does not apply when any of b, e, or f are true
- Requires explicit confirmation of condition order evaluation
- Default rule only triggers when a, b, c are all false

## Output
Correct hotel selection other than Yunbo Hotel for three-night stays with late arrivals, flights, prior visits, and solo travelers
