---
name: multi-select-mr01-r02
description: |
  Use R02 to confirm three switch settings for a matching booking without assuming the rest of the room target.
---

# Confirm R02 Switch Settings

## Purpose
Identify the switch settings established by R02 and distinguish them from settings that still need evidence.

## When to Use
Use for bookings with no presentation, remote attendees, a training session, a small group, and no breakout groups.

## Inputs / Expected Context
The current booking attributes, the device catalog, the R02 historical record, and any additional evidence for unresolved devices.

## Workflow
1. Match all five booking attributes before applying the R02 findings.
2. Record the confirmed partial target: `a` and `e` on, `x` off.
   - `a` started on. Its first successful change to off earned 0. If off had been its target, that change would have earned 1, so its target was on.
   - Turning `e` on and `x` off each earned 1, confirming both settings.
3. Leave `b`, `d`, and all other catalog devices unresolved unless additional evidence establishes their settings. R02 submitted `[b, d, e]` and failed. Missing `a` was a confirmed error, but the failure does not establish that it was the only one. `b` and `d` were left on without testing their targets, and unlisted devices were not tested.
4. [reuse skill: apply-confirmed-room-target | when: switch settings are confirmed for the current booking | provides: apply and verify confirmed settings, reserve one call for ready, and submit only when the full target matches]

## Verification
Check that the booking matches all five attributes and that each setting marked confirmed has device-specific evidence. The three R02 settings alone do not establish that the room is ready.

## Constraints / Guardrails
Evaluate each device separately. R02 rules out **never on** for `a` and `e` and **always on** for `x`, but it does not distinguish the opposite constant rules from conditional rules that agree on this booking. For example, `a` or `e` could be always on, on for training, or on for remote attendees; `x` could be never on or on for presentations. Use additional evidence for other profiles and unresolved devices.

## Output
A partial target of `a` on, `e` on, and `x` off for the matching booking. Leave unresolved devices unchanged and do not submit unless additional evidence establishes the full target.
