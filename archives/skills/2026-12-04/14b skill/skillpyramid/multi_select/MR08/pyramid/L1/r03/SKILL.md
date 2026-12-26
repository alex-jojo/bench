---
name: multi-select-mr08-r03
description: |
  Provisional Skill for Room Setup with Breakout Group Handling
---

# Provisional Skill for Room Setup with Breakout Group Handling

## Purpose
Configure devices for remote training sessions with large meetings and breakout groups, delegating device f management to a dedicated atomic skill.

## When to Use
When the booking attributes include:
- `remote_attendees: true`
- `training: true`
- `large_meeting: true`
- `breakout_groups: true`

## Inputs / Expected Context
- Observation of `remote_attendees: true`, `training: true`, `large_meeting: true`, and `breakout_groups: true` in the booking attributes.

## Workflow
1. Check if `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all true in the current booking.
2. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f is on]
3. Turn on devices **a, b, d** (device f is handled by the reused skill).
4. Turn off devices **e** and **y** (if initially on).
5. Confirm the final on-list includes `["a", "b", "d", "f"]` and excludes `["e", "y"]`.

## Verification
- Device `f` must be present in the final on-list via the reused skill.
- Devices `a, b, d` must be on, and `e, y` must be off.
- Task success depends on all conditions being met.

## Constraints / Guardrails
- This rule applies **only** when all four attributes (`remote_attendees`, `training`, `large_meeting`, `breakout_groups`) are true.
- Device `f` is managed exclusively by the `breakout-groups-device-f-on` skill when `breakout_groups: true`.
- Does not override other device rules for attributes not specified here.

## Output
Final on-list `["a", "b", "d", "f"]` with `e` and `y` off, ensuring compliance with remote training and breakout group policies.
