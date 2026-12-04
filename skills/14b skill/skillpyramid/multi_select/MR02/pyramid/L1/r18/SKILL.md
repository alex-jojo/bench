---
name: multi-select-mr02-r18
description: |
  Provisional Skill for Instance R18 with breakout-group reuse
---

# Provisional Skill for Instance R18

## Purpose
Apply breakout-group device control when `breakout_groups` is true, and handle additional conditions for `remote_attendees` and `large_meeting`.

## When to Use
When the booking attributes include `breakout_groups`:true and `remote_attendees`:true with `large_meeting`:true.

## Inputs / Expected Context
- Observation of `breakout_groups`:true and `remote_attendees`:true and `large_meeting`:true in booking attributes.
- Current device states from the initial observation.

## Workflow
1. Verify that `breakout_groups`:true, `remote_attendees`:true, and `large_meeting`:true in booking attributes.
2. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core device setup for breakout groups]
3. Confirm that only devices **a** and **b** are on using the `ready()` call.

## Verification
- Final on-list must be exactly `["a", "b"]`.
- No other devices should be on.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when `breakout_groups`:true** and `remote_attendees`:true with `large_meeting`:true.
- Conflicts with other attributes are resolved by higher-level skills.
- This skill does not address device requirements for other attributes beyond those specified.

## Output
- Devices **a** and **b** are on.
- All other devices are off.
- The room is marked as ready (`ready()` call succeeds).
