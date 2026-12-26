---
name: multi-select-mr02-r03
description: |
  Provisional Skill for Room Setup (Instance R03) with breakout-group delegation
---

# Provisional Skill for Room Setup (Instance R03)

## Purpose
Handle room setup for the specific combination of `remote_attendees`, `training`, and `breakout_groups` attributes, delegating core breakout-group device control to a shared atomic skill.

## When to Use
When `remote_attendees`, `training`, and `breakout_groups` are all **true**, and the room requires additional device adjustments beyond the core breakout-group configuration.

## Inputs / Expected Context
- Observation of `remote_attendees`:true, `training`:true, and `breakout_groups`:true in booking attributes.
- Current device states from the initial observation.
- Reuse of [reuse skill: breakout-group-device-control | when: breakout_groups:true | provides: core device setup for breakout groups].

## Workflow
1. Verify that `remote_attendees`, `training`, and `breakout_groups` are all **true** in the booking attributes.
2. [reuse skill: breakout-group-device-control | when: breakout_groups:true | provides: core device setup for breakout groups]
   - Ensures devices **a** and **b** are on, and all other devices are off.
3. After applying the breakout-group setup, explicitly turn on device **d** if it is not already on.
4. Explicitly turn off device **y** if it is not already off.
5. Confirm that the final on-list is `["a", "b", "d"]` and **y** is off using the `ready()` call.

## Verification
- Final on-list must be exactly `["a", "b", "d"]`.
- Device **y** must be off.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when** `remote_attendees`, `training`, and `breakout_groups` are all **true**.
- Conflicts with the `breakout-group-device-control` skill are resolved by explicitly overriding additional device states (**d** on, **y** off) after the core breakout-group setup.
- The `task_success` failure in prior episodes may have resulted from unaddressed device states (**d** and **y**) or incorrect assumptions about their required states.

## Output
- Devices **a**, **b**, and **d** are on.
- Device **y** is off.
- The room is marked as ready (`ready()` call succeeds).
