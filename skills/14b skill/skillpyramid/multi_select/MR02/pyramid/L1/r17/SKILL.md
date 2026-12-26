---
name: multi-select-mr02-r17
description: |
  Provisional Skill for Instance R17 with Reuse
---

# Provisional Skill for Instance R17 with Reuse

## Purpose
Delegate device enablement for presentation, remote attendees, large meetings, and breakout groups to a shared rule, while retaining task-specific logic for unresolved attributes.

## When to Use
When a meeting has `presentation = true` and `remote_attendees = true`, and optionally other attributes like `large_meeting` or `breakout_groups` that may require additional devices.

## Inputs / Expected Context
- Task attributes: `presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`
- No other context (e.g., training, small group) is considered for device enablement beyond the shared rule

## Workflow
1. [reuse skill: enable-device-when-attribute | when: `presentation` or `remote_attendees` | provides: device enablement based on attributes]
2. Confirm that devices `c` (Projector) and `d` (Video conferencing terminal) are enabled via the shared rule
3. If `large_meeting` or `breakout_groups` are true, additional devices will be enabled through the shared rule

## Verification
- Confirm that devices `c` and `d` are enabled when `presentation` and `remote_attendees` are true
- Verify that devices `b` (Door occupancy sign) and `f` (Shared whiteboard link) are only enabled if their corresponding attributes (`large_meeting`, `breakout_groups`) are true

## Constraints / Guardrails
- This skill does not consider other attributes (e.g., `training`, `main lighting`) for device enablement
- Device enablement is strictly tied to the four attributes handled by the shared rule

## Output
A list of enabled devices including `c` and `d` for `presentation` and `remote_attendees`, with potential additions for `b` or `f` based on other attributes
