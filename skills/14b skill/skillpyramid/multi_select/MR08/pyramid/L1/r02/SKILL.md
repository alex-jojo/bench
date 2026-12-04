---
name: multi-select-mr08-r02
description: |
  Provisional Skill for Room Setup with Breakout Groups Optimization
---

# Provisional Skill for Room Setup with Breakout Groups Optimization

## Purpose
Configure room devices for breakout group sessions while managing non-breakout-specific requirements.

## When to Use
When booking attributes include `presentation: true` and `breakout_groups: true`.

## Inputs / Expected Context
- Observation of booking attributes: `presentation: true`, `large_meeting: true`, `breakout_groups: true`.
- Initial device states (on/off) for devices a, b, c, d, e, f, x.

## Workflow
1. Check if `presentation: true` and `breakout_groups: true` in the booking attributes.
2. If true, turn off devices `a`, `d`, and `x` if they are initially on.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
4. Turn on devices `c` and `e` if they are initially off.
5. Confirm final on-list contains `["b","c","e","f"]` (device `b` state depends on other rules).

## Verification
- Device `f` must be present in the final on-list when `breakout_groups` is true (delegated to breakout-groups-device-f-on).
- Devices `c` and `e` must be on for `presentation: true` and `breakout_groups: true`.
- Task success depends on all required devices being on and others off.

## Constraints / Guardrails
- This rule applies **only** when `presentation: true` and `breakout_groups: true`.
- Device `f` state is strictly managed by the breakout-groups-device-f-on skill.
- No effect if `breakout_groups` is false or `presentation` is false.
