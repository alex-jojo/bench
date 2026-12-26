---
name: multi-select-mr01-r16
description: |
  Identify the complete room target for the verified R16 booking and delegate switch changes and readiness submission.
---

# Reuse the Verified R16 Room Target

## Purpose
Use the successful R16 episode to establish every catalog device’s target state for an exact booking match.

## When to Use
Use only when presentation and remote attendance are both true, and training, large meeting, and breakout groups are all false.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest room on-list, episode status, and remaining call count.

## Workflow
1. Check all five booking attributes. If any differ or are unknown, do not apply the R16 target.
2. For an exact match, set the complete target on-list to `[a, b, c, d]`. Every other catalog device must be off, including `f` and `x`.
3. Pass the complete target and current room state to the shared helper.

[reuse skill: apply-confirmed-room-target | when: the booking exactly matches R16 | provides: verified switch changes and readiness submission once the complete target matches]

## Verification
R16 started with `[d, f, x]`. Turning `a`, `b`, and `c` on and `f` and `x` off each earned one point. `d` stayed on without a switch call. The successful `ready` ended with `[a, b, c, d]`, confirming the exact target, including untouched devices. The submission’s zero reward was expected.

## Constraints / Guardrails
Evaluate policy candidates separately for each device. R16 rules out “never on” for `a`–`d`, “always on” for every other device, and any conditional rule that predicts the opposite state for this booking. It does not identify which attributes govern a device: “always on,” “on for presentations,” and “on only when both presentation and remote attendance are true” all fit an on device. “Never on,” “on for training,” and “on for large meetings” all fit an off device. Do not extrapolate this target to another booking combination.

## Output
The complete R16 target and the shared helper’s result for a matching booking; no R16 target for a booking that differs or cannot be verified.
