---
name: multi-select-mr11-r05
description: |
  Provisional Skill for Instance R05 with breakout-group delegation
---

# Provisional Skill for Instance R05

## Purpose
Configure devices for remote attendees, large meetings, and breakout groups by reusing breakout-group-specific logic.

## When to Use
Triggered when booking attributes include `remote_attendees = true`, `large_meeting = true`, and `breakout_groups = true`.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes: `remote_attendees = true`, `large_meeting = true`, `breakout_groups = true`

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups = true | provides: breakout group device states]
2. Turn off device **c** if it is not already off.
3. Confirm all required devices are in their target states.

## Verification
- Devices **a**, **b**, **f** must be on (via breakout-group configuration).
- Devices **d**, **x**, **y** must be off (via breakout-group configuration).
- Device **c** must be off.
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This configuration applies **only** when `remote_attendees = true`, `large_meeting = true`, and `breakout_groups = true`.
- Device **c** is explicitly turned off in this scenario, independent of breakout-group logic.
- Other attributes (e.g., `training`) may require additional device adjustments, which are handled in separate skills.

## Output
- Final on-list containing **a**, **b**, **f** and excluding **c**, **d**, **x**, **y**.
