---
name: multi-select-mr02-r02
description: |
  Provisional Skill with breakout-group delegation
---

# Multi-Select MR02 R02 with Breakout Group Handling

## Purpose
Enforce device configuration for `presentation` and `training` scenarios, with delegation to breakout-group rules when applicable.

## When to Use
When `presentation`:true and `training`:true, and optionally when `breakout_groups`:true (delegation to breakout-group rule).

## Inputs / Expected Context
- Observation of `presentation`:true and `training`:true
- Current device states from the initial observation
- Booking attributes (including potential `breakout_groups`:true)

## Workflow
1. Check if `breakout_groups` is true in the booking attributes:
   [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: core breakout group setup]
2. If breakout_groups is false, follow original rule:
   - Turn on devices **b** and **c**
   - Turn off devices **a**, **d**, and **x**
   - Device **e** is not required in this context
3. Confirm final state using `ready()` call

## Verification
- If `breakout_groups` is true: Final on-list must be `["a", "b"]`
- If `breakout_groups` is false: Final on-list must be `["b", "c"]` (excluding **a**, **d**, **x**)
- The `ready()` call must succeed after configuration

## Constraints / Guardrails
- This rule applies **only when `presentation` and `training` are both true**
- If `breakout_groups` is true, delegation to breakout-group-device-control takes precedence
- Conflicts with other attributes (e.g., `large_meeting`, `remote_attendees`) are resolved by higher-level skills

## Output
- Devices **b** and **c** are on (when `breakout_groups` is false)
- Devices **a** and **b** are on (when `breakout_groups` is true)
- All other devices are off
- The room is marked as ready (`ready()` call succeeds)
