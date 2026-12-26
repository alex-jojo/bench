---
name: multi-select-mr02-r13
description: |
  Provisional Skill for Room Setup with Breakout Group Control
---

# Room Setup with Breakout Group Control

## Purpose
Delegate to [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core breakout group device setup] and extend with additional requirements when `presentation` and `training` are also true.

## When to Use
When `breakout_groups`:true, `presentation`:true, and `training`:true in the booking attributes.

## Inputs / Expected Context
- Observation of `breakout_groups`:true, `presentation`:true, and `training`:true in the booking attributes.
- Current device states from the initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensures a and b are on, others off]
2. Verify that `presentation` and `training` are true.
3. Turn on device **c** if it is not already on.
4. Confirm that only **a**, **b**, and **c** are on using the `ready()` call.

## Verification
- The reused skill ensures `["a", "b"]` are on and others off.
- Device **c** is turned on to achieve final on-list `["a", "b", "c"]`.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when `breakout_groups`, `presentation`, and `training` are all true**.
- Conflicts with other attributes (e.g., `large_meeting`, `remote_attendees`) are resolved by higher-level skills.
- This skill builds on `breakout-group-device-control` and adds device **c** for the specific combination of attributes.

## Output
- Devices **a**, **b**, and **c** are on.
- All other devices are off.
- The room is marked as ready (`ready()` call succeeds).
