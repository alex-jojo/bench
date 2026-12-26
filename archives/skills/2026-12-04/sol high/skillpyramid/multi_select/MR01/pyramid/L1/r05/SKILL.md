---
name: multi-select-mr01-r05
description: |
  Identify the exact room target for the R05 booking profile and delegate switch changes and readiness submission.
---

# Room Setup for the R05 Booking Profile

## Purpose
Use the successful R05 episode to establish the complete target state for bookings with the same attributes, regardless of starting switch settings.

## When to Use
Use when all five attributes match R05: no presentation, remote attendees, no training, a large group, and breakout groups.

## Inputs / Expected Context
The current booking’s five attributes, the device catalog, and the latest complete `on` list, episode `status`, and `calls_left`.

## Workflow
1. Confirm that all five booking attributes match R05. If any differ or are unknown, do not use R05 alone to set the target.
2. Establish the exact target on-list: `a`, `b`, `d`, `e`, and `f`. Every other catalog device, including `c`, must be off.
3. [reuse skill: apply-confirmed-room-target | when: the booking matches R05 and the complete target is known | provides: one-at-a-time mismatch correction, updated-state verification, and readiness submission]

## Verification
R05 started with `a`, `b`, and `c` on. Turning `c` off and turning `d`, `e`, and `f` on each earned reward `1`. Although `ready()` earned `0`, `task_success: true` confirms the entire final on-list, including the untouched `a` and `b`. The delegated skill verifies that the live on-list matches this target before submission.

## Constraints / Guardrails
Evaluate each device independently. For `a`, `b`, `d`, `e`, and `f`, R05 rules out “never on,” but “always on,” “on when remote attendees join,” and “on when the group is large and uses breakouts” all fit. For `c`, R05 rules out “always on,” but “never on” and “on when a presentation or training is planned” both fit. This record alone does not resolve any other booking profile.

## Output
For a matching booking, the complete R05 target and the outcome of applying it through the delegated skill.
