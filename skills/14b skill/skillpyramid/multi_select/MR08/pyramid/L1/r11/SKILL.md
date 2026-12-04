---
name: multi-select-mr08-r11
description: |
  Provisional Skill for Setup Policy with Reuse
---

# Provisional Skill for Setup Policy

## Purpose
Configure devices for training sessions with breakout groups, delegating device `f` management to a shared rule.

## When to Use
When `training` is true and `breakout_groups` is true.

## Inputs / Expected Context
- Observation of `training: true` and `breakout_groups: true` in booking attributes.
- Initial room state (devices `a`, `b`, `c`, `d`, `e`, `f`, `y`).

## Workflow
1. Check if `training` is true and `breakout_groups` is true in the booking.
2. If true, ensure devices `a`, `b`, `c`, `d`, and `e` are turned on.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups=true | provides: device f on]
4. Confirm device `y` is turned off.
5. Verify all required devices are on and others are off before calling `ready()`.

## Verification
- Devices `a`, `b`, `c`, `d`, `e` must be on.
- Device `f` must be on (via reuse reference).
- Device `y` must be off.
- Task success depends on all conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `training` and `breakout_groups` are both true.
- Device `f` state is managed by the shared rule `breakout-groups-device-f-on`.
- Does not override other device rules for other attributes.
- No effect if `training` or `breakout_groups` is false.

## Output
Devices `a`, `b`, `c`, `d`, `e`, and `f` are on; device `y` is off when `training` and `breakout_groups` are true.
