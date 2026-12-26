---
name: multi-select-mr08-r06
description: |
  Provisional Skill for Instance R06 with breakout-groups rule reuse
---

# Provisional Skill for Instance R06

## Purpose
Configure devices for bookings with presentation, remote attendees, training, and large meetings, delegating breakout-group device handling to a shared rule.

## When to Use
When the booking includes `presentation`, `remote_attendees`, `training`, and `large_meeting` attributes (all true), and `breakout_groups` is false.

## Inputs / Expected Context
- Observation of `presentation`, `remote_attendees`, `training`, and `large_meeting` all true.
- Observation of `breakout_groups` false.

## Workflow
1. Ensure devices `d` and `e` are turned on (confirmed by reward for setting them on).
2. Ensure devices `a`, `b`, and `c` are turned off (initial state had them on, but task failed with them on).
3. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: ensure device f is on]

## Verification
- Devices `d` and `e` must be on.
- Devices `a`, `b`, and `c` must be off.
- Device `f` is on only if `breakout_groups` is true (handled by reuse).

## Constraints / Guardrails
- This rule applies **only** when `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true, and `breakout_groups` is false.
- Device `x` is not required in this configuration.
- Task failure may occur if `a`, `b`, or `c` are left on.

## Output
- Devices `d` and `e` are on.
- Devices `a`, `b`, and `c` are off.
- Device `f` is on if `breakout_groups` is true (delegated via reuse).
