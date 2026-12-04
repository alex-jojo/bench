---
name: multi-select-mr02-r15
description: |
  Provisional Skill with Reuse Reference for Complex Breakout Groups
---

# Multi-Select Configuration for Complex Breakout Groups

## Purpose
Delegate the core breakout group setup to the shared `breakout-group-device-control` skill and address additional requirements from `presentation`, `remote_attendees`, and `large_meeting` attributes.

## When to Use
When `presentation`, `remote_attendees`, `large_meeting`, and `breakout_groups` are all true in the booking attributes.

## Inputs / Expected Context
- Observation of all four attributes (`presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`) being true.
- Current device states from the initial observation.

## Workflow
1. [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: core breakout group setup]
2. Verify that `presentation`, `remote_attendees`, and `large_meeting` are also true.
3. If additional devices (e.g., `c`, `d`, `e`) are required by higher-level policies, explicitly turn them on.
4. Ensure `f` and `x` remain off.
5. Confirm the final on-list matches the target state using `ready()`.

## Verification
- Final on-list must include `a` and `b` (from reuse reference).
- Additional devices (e.g., `c`, `d`, `e`) must be on if required by higher-level policies.
- `f` and `x` must remain off.
- The `ready()` call must succeed after this configuration.

## Constraints / Guardrails
- This rule applies **only when all four attributes** (`presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`) are true.
- Conflicts with other attributes are resolved by higher-level skills that extend this rule.
- This skill **does not** address device requirements for other attributes (e.g., `training`) unless explicitly specified.

## Output
- Devices `a` and `b` are on (from reuse reference).
- Additional devices (e.g., `c`, `d`, `e`) are on if required by higher-level policies.
- Devices `f` and `x` are off.
- The room is marked as ready (`ready()` call succeeds).
