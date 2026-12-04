---
name: breakout-group-device-control
description: |
  Ensure devices a and b are on when breakout_groups is true, and all other devices are off.
---

# Breakout Group Device Control

## Purpose
Enforce the core requirement that devices **a** and **b** must be turned on, and all other devices turned off, specifically when `breakout_groups` is true.

## When to Use
When the booking attributes include `breakout_groups`:true, regardless of other attributes (e.g., `presentation`, `training`, `large_meeting`, `remote_attendees`).

## Inputs / Expected Context
- Observation of `breakout_groups`:true in the booking attributes.
- Current device states from the initial observation.

## Workflow
1. Verify that `breakout_groups` is true in the booking attributes.
2. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core device setup for breakout groups]
3. Confirm that only **a** and **b** are on using the `ready()` call.

## Verification
- Final on-list must be exactly `["a", "b"]`.
- No other devices should be on.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when `breakout_groups` is true**.
- Conflicts with other attributes (e.g., `presentation`, `training`) are resolved by higher-level skills that extend this rule.
- This skill does not address device requirements for other attributes (e.g., `remote_attendees`, `large_meeting`).

## Output
- Devices **a** and **b** are on.
- All other devices are off.
- The room is marked as ready (`ready()` call succeeds).
