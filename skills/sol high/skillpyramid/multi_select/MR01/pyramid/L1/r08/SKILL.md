---
name: multi-select-mr01-r08
description: |
  Match the current booking to the verified R08 profile before applying its exact room target.
---

# Set Up the Room for the R08 Booking Profile

## Purpose
Use the successful R08 episode to establish the exact room target for a booking with the same five attributes.

## When to Use
Use when there is no presentation, remote attendees are joining, the session is training, the group is large, and there are no breakout groups.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest room observation, including the complete `on` list, `status`, and `calls_left`.

## Workflow
1. Check all five booking attributes. If any differ or are unknown, do not apply the R08 target on this evidence alone.
2. For an exact match, establish the full target: `a`, `b`, `d`, and `e` on; every other catalog device off.
3. [reuse skill: apply-confirmed-room-target | when: the current booking matches all five R08 attributes | provides: apply and verify the exact target, reserve one call for ready, and submit immediately if the room already matches]

## Verification
In R08, turning `a` and `b` on and `f` off each earned 1 point. The successful submission confirmed the complete on-list `[a, b, d, e]`, including `d` and `e`, which were already on and never touched. Use the final on-list as evidence of the target, not the historical actions as a script.

## Constraints / Guardrails
Evaluate each device separately and do not generalize from one booking. For each of `a`, `b`, `d`, and `e`, R08 rules out “never on” and “on exactly when a presentation is planned,” but both “always on” and “on exactly when remote attendees are joining” still fit. For `f`, R08 rules out “always on” and “on exactly when remote attendees are joining,” but both “never on” and “on exactly when breakout groups are planned” still fit. Other one- or two-attribute rules that produce the same states in R08 remain possible.

## Output
For a matching booking, the exact target is passed to the shared skill for application and readiness submission. For a nonmatching or unconfirmed booking, this skill establishes no target.
