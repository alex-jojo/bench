---
name: multi-select-mr01-r06
description: |
  Infer the switch settings confirmed by R06 and distinguish them from settings that need more evidence.
---

# Infer Room Settings from R06

## Purpose
Use R06’s recorded switch rewards to establish a partial room target without treating a failed submission as evidence about every device.

## When to Use
Apply the confirmed R06 settings to bookings with a presentation, no remote attendees, no training, a large group, and breakout groups. For other bookings, use R06 only to check whether candidate device rules fit the evidence.

## Inputs / Expected Context
Use the current booking attributes, the device catalog, the R06 starting settings and recorded rewards, and any additional historical records that can resolve unknowns.

## Workflow
1. For an exact R06 booking match, set the target to **`a` on, `e` on, and `x` off**, regardless of their current settings:
   - `a` and `e` started off and each earned reward `1` on the first switch to on. This confirms their on targets and rules out “never on” for either.
   - `x` started off and earned reward `0` on its first successful switch to on. If on had been its target, that change would have earned `1`. This confirms its off target and rules out “always on.”
   - `b` and `c` started on and were never tested. R06 submitted `[a,b,c,e,x]` and failed. The known `x` mismatch is enough to explain the failure, so neither `b` nor `c` is resolved.
2. Evaluate rules separately for each device. Retain any constant rule or rule using at most two booking attributes that fits the evidence. R06 does not distinguish “always on” from “on for presentations” for `a` or `e`, or “never on” from “on for remote attendees” for `x`. Use successful final on-lists and other compatible evidence to resolve unknowns.
3. [reuse skill: apply-confirmed-room-target | when: one or more switch targets are confirmed for the current booking | provides: apply confirmed mismatches, verify each update, and reserve submission until the full target is known and matched]

## Verification
Check all five booking attributes before applying the R06-specific settings. The historical `ready` status confirms submission, not correctness.

## Constraints / Guardrails
Do not infer targets for `b` or `c` from their starting settings or from the failed result. Do not generalize the three confirmed settings to a different booking without supporting evidence.

## Output
A confirmed target for `a`, `e`, and `x` on an exact R06 match, with `b` and `c` explicitly unresolved unless additional evidence establishes their settings.
