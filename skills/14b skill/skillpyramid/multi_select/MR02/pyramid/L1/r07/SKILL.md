---
name: multi-select-mr02-r07
description: |
  **Skill:**
---

When `remote_attendees` and `training` are true, ensure devices **a**, **b**, and **d** are on using the shared breakout-group logic for **a** and **b**.

# Remote-Training Device Setup with Breakout Group Base

## Purpose
Enforce the requirement that devices **a**, **b**, and **d** must be on when both `remote_attendees` and `training` are true, relying on the `breakout-group-device-control` skill to handle the core breakout-group logic for **a** and **b**.

## When to Use
When `remote_attendees` is true and `training` is true, regardless of other attributes (e.g., `presentation`, `large_meeting`, `breakout_groups`).

## Inputs / Expected Context
- Observation of `remote_attendees`:true and `training`:true in booking attributes.
- Current device states from the initial observation.
- `breakout-group-device-control` skill available for reuse.

## Workflow
1. Verify that `remote_attendees` and `training` are both true.
2. [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: ensures a and b are on, others off]
3. Turn on device **d** if it is not already on.
4. Confirm the final on-list matches `["a", "b", "d"]` using the `ready()` call.

## Verification
- Final on-list must be exactly `["a", "b", "d"]`.
- The `ready()` call must succeed after this configuration.
- Device **d** must be explicitly turned on if not already on.

## Constraints / Guardrails
- This rule applies **only when `remote_attendees` and `training` are both true**.
- The `breakout-group-device-control` skill ensures **a** and **b** are on and others off; this skill then adds **d** to the on-list.
- Conflicts with other attributes (e.g., `presentation`, `large_meeting`) are resolved by higher-level skills that extend this rule.

## Output
- Devices **a**, **b**, and **d** are on.
- The room is marked as ready (`ready()` call succeeds).
