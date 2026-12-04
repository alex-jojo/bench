---
name: multi-select-mr10-r15
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Skill for Room Setup with Breakout Group Delegation

## Purpose
Configure room devices for remote training sessions, with special handling for breakout groups and unresolved edge cases.

## When to Use
- When `remote_attendees` and `training` are both true in the booking attributes.

## Inputs / Expected Context
- Observation of `remote_attendees: true` and `training: true` in the current booking.
- Awareness of potential `breakout_groups` state (true or false).

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensures devices a and b are on]
2. Turn on device **e** if it is not already on.
3. Turn off device **x** if it is not already off.

## Verification
- Confirm that **a**, **b**, and **e** are on, and **x** is off in the final `on-list`.
- Verify that the room is marked as `ready` only when all target devices match policy requirements.

## Constraints / Guardrails
- This configuration assumes `breakout_groups` may be true or false; if true, the shared skill handles **a** and **b**.
- Device **d** and **f** states are unresolved and may require additional rules.
- Failure may indicate missing dependencies (e.g., `large_meeting` state).

## Output
- Final room state with **a**, **b**, and **e** on, **x** off, and readiness status based on policy compliance.
