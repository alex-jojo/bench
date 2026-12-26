---
name: multi-select-mr10-r16
description: |
  Ensure presentation devices and remote support with breakout group delegation
---

# Breakout Group and Presentation Device Activation

## Purpose
Ensure devices `c` and `d` are on for presentation with remote attendees, while delegating breakout group activation to shared skill.

## When to Use
- When `presentation: true` and `remote_attendees: true` in the booking attributes.

## Inputs / Expected Context
- Observation of `presentation: true` and `remote_attendees: true` in the current booking.
- Check if `breakout_groups: true` is also present in the booking attributes.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: devices a and b on]
2. Turn on device **c** if it is not already on.
3. Turn on device **d** if it is not already on.
4. Turn off devices **f** and **x** if they are currently on.

## Verification
- Confirm that **a**, **b**, **c**, and **d** are in the `on` state in the final `on-list`.
- Ensure **f** and **x** are off if they were initially on.

## Constraints / Guardrails
- This rule applies **only** when `presentation: true` and `remote_attendees: true`. Other attributes (e.g., `training`, `large_meeting`) are not considered here unless explicitly checked.
- Breakout group activation for **a** and **b** is delegated to the shared skill `breakout-groups-activate-a-b`.

## Output
- Devices **a**, **b**, **c**, and **d** are on, satisfying the presentation and remote attendance requirements.
- Devices **f** and **x** are off if they were initially on.
