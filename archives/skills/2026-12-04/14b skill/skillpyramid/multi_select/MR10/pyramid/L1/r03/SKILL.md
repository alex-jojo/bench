---
name: multi-select-mr10-r03
description: |
  Provisional Skill for Instance R03 with Breakout Group Delegation
---

# Provisional Skill for Instance R03

## Purpose
Handle breakout group configuration for instance R03 by delegating core device activation to a shared skill and applying instance-specific rules for additional devices.

## When to Use
- When `breakout_groups` is explicitly set to **true** in the booking attributes.

## Inputs / Expected Context
- Observation of `breakout_groups: true` in the current booking.
- Access to device states for **a**, **b**, **d**, and **y**.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: activate devices a and b]
2. When `breakout_groups` is true, turn on device **d** if it is not already on.
3. When `breakout_groups` is true, turn off device **y** if it is not already off.

## Verification
- Confirm that devices **a** and **b** are in the `on` state via the reused skill's output.
- Confirm that device **d** is in the `on` state and device **y** is in the `off` state in the final `on-list`.

## Constraints / Guardrails
- This rule applies **only** when `breakout_groups` is true.
- The reuse reference ensures **a** and **b** are activated, but other devices (**d**, **y**) require explicit handling.
- Unresolved attributes like `training`, `remote_attendees`, or `large_meeting` may affect task success but are not addressed here.

## Output
- Devices **a**, **b**, and **d** are on; device **y** is off, satisfying breakout group configuration requirements for instance R03.
