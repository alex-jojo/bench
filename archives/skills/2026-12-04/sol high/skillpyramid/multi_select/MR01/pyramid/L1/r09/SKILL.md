---
name: multi-select-mr01-r09
description: |
  Set up the room for an R09 booking using its historically verified target on-list.
---

# Set Up the Room for an R09 Booking

## Purpose
Recognize the R09 booking profile and supply its exact switch target for room setup.

## When to Use
Use only when the booking has a presentation, no remote attendees, no training, a large group, and no breakout groups.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest room observation, including the complete `on` list, `status`, and `calls_left`.

## Workflow
1. Check all five booking attributes against the R09 profile. If any differ or are unknown, do not apply the R09 target; use additional evidence for the current booking.
2. For an exact match, set the target on-list to `[a, b, c, e]`. Every other catalog switch must be off.
3. [reuse skill: apply-confirmed-room-target | when: the current booking matches R09 and its exact target is established | provides: one-at-a-time correction of mismatches, verification after each call, and submission only on a full match, immediately if already matched]

## Verification
In the successful R09 episode, the room started at `[b, d, x]`. Turning `a`, `c`, and `e` on and `d` and `x` off each earned reward `1`. The successful final on-list `[a, b, c, e]` also confirms that `b` was required even though it was never switched. The `ready` call earned `0`, which does not contradict success. For the current booking, use the helper’s verification and submission result.

## Constraints / Guardrails
Evaluate each device separately. R09 rules out “never on” for `a`, `b`, `c`, and `e`, and “always on” for `d` and `x`. It does not establish the opposite constants. For each on-device, always on, presentation alone, and presentation AND large group all fit this episode. For each off-device, never on, remote attendees alone, and training alone all fit. R09 does not distinguish these alternatives on other bookings. A zero switch reward alone does not establish a target state.

## Output
An exact target for a matching R09 booking and, if the helper verifies and submits it, an accepted readiness confirmation. No R09 target is supplied for a nonmatching or unresolved booking.
