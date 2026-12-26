---
name: multi-select-mr08-r17
description: |
  Provisional Skill for Room Setup with Breakout Groups Handling
---

# Provisional Room Setup with Breakout Groups Handling

## Purpose
Configure devices a, b, and d for meetings with presentation, remote attendees, and large groups, while delegating breakout group device handling to a shared skill.

## When to Use
When `presentation`, `remote_attendees`, and `large_meeting` are all true in the booking attributes.

## Inputs / Expected Context
- Observation of `presentation: true`, `remote_attendees: true`, and `large_meeting: true`
- Current device states from the room observation

## Workflow
1. Check if `presentation`, `remote_attendees`, and `large_meeting` are all true in the booking.
2. If true, ensure devices **a**, **b**, and **d** are turned on.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
4. Confirm devices **a**, **b**, **d**, and **f** (if breakout_groups is true) are in the final on-list.

## Verification
- Devices **a**, **b**, and **d** must be present in the final on-list when `presentation`, `remote_attendees`, and `large_meeting` are true.
- Device **f** must be present in the final on-list when `breakout_groups` is true.
- Task success depends on these conditions being met.

## Constraints / Guardrails
- This rule applies **only** when `presentation`, `remote_attendees`, and `large_meeting` are all true.
- Does not override other device rules for other attributes.
- No effect if `presentation`, `remote_attendees`, or `large_meeting` are false.
- Breakout group handling is delegated to the shared skill `breakout-groups-device-f-on`.

## Output
Devices **a**, **b**, and **d** are on when `presentation`, `remote_attendees`, and `large_meeting` are true, with device **f** additionally on if `breakout_groups` is true.
