---
name: multi-select-mr08-r19
description: |
  Provisional Skill with Reuse: Ensures devices a, e, and y are adjusted when breakout_groups and training are true, delegating device f handling to a shared rule.
---

# Breakout Groups and Training Device Setup

## Purpose
Turn on devices a and e, turn off device y, and ensure device f is on when breakout_groups and training are both true.

## When to Use
When the booking attributes include `breakout_groups: true` and `training: true`.

## Inputs / Expected Context
- Observation of `breakout_groups: true` and `training: true` in the booking attributes.
- Initial device states from the observation.

## Workflow
1. Check if `breakout_groups` is true and `training` is true in the current booking.
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
3. If both attributes are true, turn on devices **a** and **e** (if not already on) and turn off device **y** (if not already off).
4. Confirm the final on-list includes `a`, `e`, and `f` while excluding `y`.

## Verification
- Device `f` must be present in the final on-list when `breakout_groups` is true.
- Devices `a` and `e` must be on, and `y` must be off when both `breakout_groups` and `training` are true.
- Task success depends on all these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when both `breakout_groups` and `training` are true.
- Delegates device `f` handling to the `breakout-groups-device-f-on` skill to avoid duplication.
- Does not override other device rules for other attributes.
- No effect if `breakout_groups` or `training` is false.

## Output
Devices `a`, `e`, and `f` are on, and device `y` is off when `breakout_groups` and `training` are both true.
