---
name: multi-select-mr10-r13
description: |
  Provisional Skill for Instance R13
---

# Provisional Skill for Instance R13

## Purpose
Provisional configuration for a booking with presentation, training, and breakout groups enabled, including device-specific overrides.

## When to Use
- When `presentation: true`, `training: true`, and `breakout_groups: true` in the booking attributes.

## Inputs / Expected Context
- Observation of `presentation: true`, `training: true`, and `breakout_groups: true`.
- Initial state includes devices **d** and **y** (with **y** needing to be turned off).

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensures devices a and b are on]
2. Turn on device **d** if it is not already on.
3. Turn off device **y** if it is not already off.

## Verification
- Confirm `on-list` includes **a**, **b**, and **d** (via reuse verification for a/b and direct check for d).
- Confirm **y** is not in the `on-list`.

## Constraints / Guardrails
- Only applies to the specific combination of `presentation: true`, `training: true`, and `breakout_groups: true`.
- Device **y** must be explicitly turned off in this context (no remote attendees).
- Does not address other devices (**x**) or alternative attribute combinations.

## Output
- Final `on-list`: `["a", "b", "d"]` (task_success: true)
