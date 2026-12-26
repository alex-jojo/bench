---
name: multi-select-mr02-r12
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Handling

## Purpose
Apply room setup rules for `presentation = true` and `training = true`, while delegating breakout group configuration to a shared atomic skill when applicable.

## When to Use
When booking attributes include `presentation = true` and `training = true`, and optionally `breakout_groups = true`.

## Inputs / Expected Context
- Observation of `presentation = true` and `training = true` in booking attributes.
- Current device states from initial observation.
- Optional: `breakout_groups = true` (triggers delegation).

## Workflow
1. Verify `presentation = true` and `training = true` in booking attributes.
2. If `breakout_groups = true`, [reuse skill: breakout-group-device-control | when: breakout_groups is true | provides: core breakout group device configuration].
3. If `breakout_groups = false`:
   a. Turn off devices `f` and `y` if not already off.
   b. Ensure devices `a` and `c` are on.
4. Confirm room readiness with `ready()`.

## Verification
- If `breakout_groups = true`: Final on-list must be exactly `["a", "b"]`.
- If `breakout_groups = false`: Final on-list must include `a` and `c`, with `f` and `y` off.
- `ready()` must succeed in both scenarios.

## Constraints / Guardrails
- Only applies when `presentation = true` and `training = true`.
- If `breakout_groups = true`, this skill delegates fully to breakout-group-device-control.
- Conflicts with other attributes (e.g., `large_meeting`) are resolved by higher-level skills.
- Does not address device requirements for `remote_attendees` or `large_meeting`.

## Output
- When `breakout_groups = true`: Devices `a` and `b` on, others off.
- When `breakout_groups = false`: Devices `a` and `c` on, `f` and `y` off.
- Room marked as ready via `ready()` call.
