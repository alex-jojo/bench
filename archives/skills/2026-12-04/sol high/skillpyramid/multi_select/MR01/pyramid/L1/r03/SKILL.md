---
name: multi-select-mr01-r03
description: |
  Identify and apply the switch settings confirmed for R03-like bookings without treating them as a complete room target.
---

# Room Setup for R03-Like Bookings

## Purpose
Use the R03 record to establish the switch settings it supports and identify what still needs to be resolved.

## When to Use
Use for a small training session with remote attendees and breakout groups, but no presentation.

## Inputs / Expected Context
The current booking attributes, the device catalog, the latest room observation, and any additional policy evidence for this booking.

## Workflow
1. Confirm that all five booking attributes match R03.
2. Set the confirmed target to `a`, `b`, `d`, and `e` on and `y` off. Leave `f` and every other catalog device unresolved unless additional evidence establishes its target.
3. [reuse skill: apply-confirmed-room-target | when: R03 settings are confirmed for the current booking | provides: apply and verify confirmed settings and submit only when the complete target is known and matched]

## Verification
- Turning `a`, `b`, and `d` on and turning `y` off each earned reward 1, confirming those target states.
- `e` started on. Its first action successfully switched it off but earned 0. If off had been the target, that first flip would have earned 1, so `e` must be on.
- `f` started on and was never changed. R03 submitted `[a,b,d,f]` and failed. The missing `e` explains the failure without establishing whether `f` or any other switch was wrong. `ready` returning `ok: true` confirms submission, not correctness.

## Constraints / Guardrails
Do not generalize from this booking alone. Both “`e` is always on” and “`e` follows `remote_attendees`” fit R03; both “`y` is never on” and “`y` follows `presentation`” also fit. Use additional evidence to distinguish those rules and resolve unknown switches.

## Output
A verified partial setup with unresolved switches left unchanged, or a readiness submission if additional evidence establishes the full target and the room matches it.
