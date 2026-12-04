---
name: multi-select-mr02-r08
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Skill for Room Setup

## Purpose
Handle room setup for combinations of `training`, `remote_attendees`, `large_meeting`, and `presentation` attributes, delegating breakout group configuration to the shared atomic skill `breakout-group-device-control`.

## When to Use
When booking attributes include `training`, `remote_attendees`, `large_meeting`, or `presentation` (but not `breakout_groups`:true). If `breakout_groups`:true is present, delegate to [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: enforce a/b on, others off].

## Inputs / Expected Context
- Observation of booking attributes (e.g., `training`, `remote_attendees`, `large_meeting`, `presentation`).
- Current device states from the initial observation.

## Workflow
1. If `breakout_groups` is true in the booking attributes:
   [reuse skill: breakout-group-device-control | when: breakout_groups: true | provides: enforce a/b on, others off]
2. Else:
   a. If `training` and `remote_attendees` are both true, ensure devices **a** and **b** are on.
   b. If `large_meeting` is true, ensure devices **d** and **e** remain on.
   c. If `presentation` is false, ensure device **f** is off.
   d. Adjust other devices as needed based on attribute combinations.

## Verification
- For `training`/`remote_attendees`: Final on-list includes **a** and **b**.
- For `large_meeting`: Final on-list includes **d** and **e**.
- For `presentation`: Final on-list excludes **f**.
- If `breakout_groups`:true, verify final on-list is exactly `["a", "b"]` via `ready()`.

## Constraints / Guardrails
- Delegates breakout group setup to `breakout-group-device-control` when `breakout_groups`:true.
- Assumes other attributes (e.g., `training`, `large_meeting`) are handled by higher-level rules not conflicting with breakout group state.
- Does not override breakout group configuration if it is explicitly required.

## Output
- Device states aligned with `training`, `remote_attendees`, `large_meeting`, and `presentation` attributes.
- If `breakout_groups`:true, room is configured via `breakout-group-device-control`.
