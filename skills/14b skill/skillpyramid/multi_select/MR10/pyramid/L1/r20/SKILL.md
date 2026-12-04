---
name: multi-select-mr10-r20
description: |
  Provisional Skill for Instance R20 with Reuse
---

# Provisional Skill for Instance R20

## Purpose
Configure devices for breakout groups and training sessions with specific on/off rules for devices a, b, d, f, x, y.

## When to Use
- When `training: true` and `breakout_groups: true` and `large_meeting: false` in the booking attributes.

## Inputs / Expected Context
- Observation of `training: true`, `breakout_groups: true`, and `large_meeting: false` in the current booking.
- Initial on-list containing devices `b`, `d`, `f`, `x`, `y`.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: ensure a and b are on]
2. Turn on devices **d** and **f** if they are not already on.
3. Turn off devices **x** and **y** if they are not already off.

## Verification
- Confirm that **a**, **b**, **d**, and **f** are in the `on` state in the final `on-list`.
- Confirm that **x** and **y** are in the `off` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `training: true`, `breakout_groups: true`, and `large_meeting: false`.
- The reuse reference ensures **a** and **b** are on, while **d**, **f**, **x**, and **y** are handled explicitly in this skill.
- Does not address other attributes like `presentation` or `remote_attendees` which may have independent requirements.

## Output
- Final on-list contains `["a", "b", "d", "f"]` and excludes `["x", "y"]`.
