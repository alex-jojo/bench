---
name: multi-select-mr10-r14
description: |
  Provisional Skill with Reused Breakout Group Activation
---

# Provisional Skill with Reused Breakout Group Activation

## Purpose
Ensure device "b" remains on when `remote_attendees` and `large_meeting` are true, with fallback to breakout group activation if applicable.

## When to Use
- When `remote_attendees: true` and `large_meeting: true`.
- When `breakout_groups: true` (via reuse of shared rule).

## Inputs / Expected Context
- Observation of `remote_attendees: true` and `large_meeting: true`.
- Optionally, observation of `breakout_groups: true`.

## Workflow
1. If `breakout_groups: true`:
   [reuse skill: breakout-groups-activate-a-b | when: breakout_groups: true | provides: ensures a and b are on]
2. If `breakout_groups: false`, ensure device "b" is on:
   - Turn on device "b" if it is not already on.

## Verification
- Confirm device "b" is on in the final `on-list`.
- If `breakout_groups: true`, verify devices **a** and **b** are on via the reused skill.

## Constraints / Guardrails
- This rule applies **only** when `remote_attendees: true` and `large_meeting: true`.
- If `breakout_groups: true`, the shared rule takes precedence for devices **a** and **b**.
- Does not address other devices (e.g., **d**, **x**, **y**) which may have independent requirements.

## Output
- Device "b" is on, satisfying the remote large meeting requirement.
- If `breakout_groups: true`, devices **a** and **b** are on via the shared rule.
