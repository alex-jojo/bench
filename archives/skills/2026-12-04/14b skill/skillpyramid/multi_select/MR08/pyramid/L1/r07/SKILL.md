---
name: multi-select-mr08-r07
description: |
  Provisional Skill: Remote Setup for Large Meetings with Breakout Handling
---

# Provisional Skill: Remote Setup for Large Meetings with Breakout Handling

## Purpose
Configure devices for remote large meetings, including breakout group handling.

## When to Use
When `remote_attendees` is true and `large_meeting` is true in the booking.

## Inputs / Expected Context
- Observation of `remote_attendees: true` and `large_meeting: true` in the booking attributes.
- Current device states from the observation.

## Workflow
1. Check if `remote_attendees` is true and `large_meeting` is true in the current booking.
2. If true, ensure devices **a**, **b**, **d**, and **e** are turned on.
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
4. If `breakout_groups` is false (as in this episode), explicitly turn off device **f** to avoid conflicts.
5. Confirm device **y** is off in the final on-list to prevent task failure.

## Verification
- Devices **a**, **b**, **d**, and **e** must be on.
- Device **f** must be on if `breakout_groups` is true, otherwise off.
- Device **y** must be off in the final on-list.

## Constraints / Guardrails
- This rule applies **only** when `remote_attendees` and `large_meeting` are both true.
- Device **f** is explicitly turned off here to override the general breakout-groups rule, as `breakout_groups` was false in this context.
- Device **y** must be off to avoid task failure, though its role remains unconfirmed.

## Output
Devices **a**, **b**, **d**, and **e** are on; device **f** is on if `breakout_groups` is true, otherwise off; device **y** is off.
