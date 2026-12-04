---
name: multi-select-mr02-r01
description: |
  Breakout Group Lighting Configuration with Reuse
---

## Purpose
Delegate to the breakout-group-device-control skill to enforce the core requirement that devices **a** and **b** are on while all others are off when `breakout_groups` is true.

## When to Use
When the booking attributes include `breakout_groups`:true, and no conflicting higher-level rules override the core setup.

## Inputs / Expected Context
- Observation of `breakout_groups`:true in the booking attributes.
- Current device states from the initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core device setup for breakout groups]
2. Confirm the room is ready using the `ready()` call.

## Verification
- The reused skill ensures the final on-list is exactly `["a", "b"]`.
- No other devices should be on.
- The `ready()` call must succeed after the reuse completes.

## Constraints / Guardrails
- This rule applies **only when `breakout_groups` is true**.
- Conflicts with other attributes (e.g., `presentation`, `training`) are resolved by higher-level skills that extend the reused logic.
- This skill does not address device requirements for other attributes (e.g., `remote_attendees`, `large_meeting`).

## Output
- Devices **a** and **b** are on.
- All other devices are off.
- The room is marked as ready (`ready()` call succeeds).
