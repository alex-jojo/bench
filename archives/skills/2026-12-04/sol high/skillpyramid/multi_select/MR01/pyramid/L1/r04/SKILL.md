---
name: multi-select-mr01-r04
description: |
  Use R04’s verified room target for bookings with the same five attributes.
---

# Room Setup: Use the Verified R04 Target

## Purpose
Identify the exact device target for bookings that match R04 and delegate its application to the room-target skill.

## When to Use
Use this target for a **large, in-person training session with breakout groups and no presentation**. All five attributes must match.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest room observation.

## Workflow
1. Compare the current booking with R04: `presentation=false`, `remote_attendees=false`, `training=true`, `large_meeting=true`, and `breakout_groups=true`.
2. If all five attributes match, the exact target on-list is `a`, `b`, and `e`. Every other cataloged device must be off.
3. [reuse skill: apply-confirmed-room-target | when: the booking matches R04 and its full target is confirmed | provides: apply and verify the exact target, then submit readiness]

## Verification
In R04, turning `a` and `b` on and `f` and `y` off each earned reward `1`. The device `e` started on and was left unchanged. The final `ready` call returned `["a","b","e"]` with `task_success: true`, confirming both the included and omitted settings. The submission’s reward `0` is expected and does not contradict success.

## Constraints / Guardrails
R04 rules out “always off” for `a`, `b`, and `e`, and “always on” for every omitted device. It does not establish the converse: for example, `a` could be always on or follow `training`, and `f` could be always off or follow `presentation`. Evaluate each device separately and retain any rule using at most two booking attributes that agrees with the evidence. Do not apply R04’s on-list automatically to a different booking.

## Output
For a matching booking, the exact on-list `a`, `b`, and `e`, applied and submitted through the delegated skill. For a nonmatching booking, no target is established by R04 alone.
