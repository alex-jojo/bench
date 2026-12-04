---
name: multi-select-mr10-r17
description: |
  Provisional Skill for Room Setup with Breakout Group Delegation
---

# Provisional Room Setup with Breakout Group Delegation

## Purpose
Configure room devices based on booking attributes, delegating breakout group requirements to a specialized lower-level skill.

## When to Use
- When handling room setups for bookings with attributes like `presentation`, `remote_attendees`, `large_meeting`, or `breakout_groups`.

## Inputs / Expected Context
- Observation of booking attributes (`presentation`, `remote_attendees`, `large_meeting`, `breakout_groups`).
- Current device states from the room's on-list.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensures devices a and b are on]
2. If `presentation` is true, turn on device **a** if not already on.
3. If `remote_attendees` is true, turn on device **d** if not already on.
4. If `large_meeting` is true, ensure devices **b** and **c** are on.
5. If `breakout_groups` is false, turn off device **e** if not already off.

## Verification
- Confirm final on-list matches target states derived from booking attributes.
- Verify breakout group requirements are met via the delegated skill.

## Constraints / Guardrails
- Delegation to `breakout-groups-activate-a-b` handles breakout group requirements exclusively.
- Other attributes (e.g., `training`) are untested and not considered here.
- Does not address devices **x**, **y**, or other attributes beyond those explicitly listed.

## Output
- Final device state matching booking attributes, with breakout group requirements fulfilled via reuse.
