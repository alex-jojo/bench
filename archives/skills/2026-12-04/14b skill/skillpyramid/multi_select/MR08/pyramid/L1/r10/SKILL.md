---
name: multi-select-mr08-r10
description: |
  Provisional Skill for Instance R10 with Breakout Groups Handling
---

# Provisional Skill for Instance R10 with Breakout Groups Handling

## Purpose
Provisional configuration for room R10 with conditional device control based on booking attributes, including breakout group handling.

## When to Use
When the booking has `remote_attendees=true` and `training=true`, or when breakout groups are enabled (`breakout_groups=true`).

## Inputs / Expected Context
- Observation of booking attributes: `remote_attendees`, `training`, `presentation`, `large_meeting`, `breakout_groups`.
- Current device state from the room observation.

## Workflow
1. Check if `remote_attendees` is true and `training` is true.
2. If true, ensure devices `a` and `b` are turned on, and device `x` is turned off.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: ensure device f is on]

## Verification
- Devices `a` and `b` must be on, and `x` off when `remote_attendees=true` and `training=true`.
- Device `f` must be on when `breakout_groups=true` via the reuse reference.
- Final on-list must match the target state for `task_success`.

## Constraints / Guardrails
- Rules for `remote_attendees=true` and `training=true` apply only to the specified attribute combination.
- Breakout group handling via reuse reference applies unconditionally when `breakout_groups=true`.
- No effect if attributes do not match applicable conditions.

## Output
Final device state with `a`, `b` on; `x` off (if applicable); and `f` on (if `breakout_groups=true`).
