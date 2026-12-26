---
name: multi-select-mr11-r07
description: |
  Ensure device y is off when remote_attendees and large_meeting are true, delegating breakout-group device configuration to shared skill.
---

# Remote Meeting Large Group Configuration

## Purpose
Ensure device y is off when remote_attendees and large_meeting are true, while respecting breakout-group device configuration when applicable.

## When to Use
Triggered when booking attributes `remote_attendees: true` and `large_meeting: true`.

## Inputs / Expected Context
- Current device states (on/off list)
- Booking attributes `remote_attendees: true` and `large_meeting: true`
- Optional: `breakout_groups` attribute status

## Workflow
1. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: breakout group device configuration]
2. If `breakout_groups` is false, turn off device **y** if it is not already off.
3. Confirm device **y** is off and no other device changes are required for this condition.

## Verification
- Device **y** must be off.
- If `breakout_groups` is true, devices **a**, **b**, **f** must be on and **d**, **x**, **y** must be off (via shared skill).
- No other device state changes are required for this condition.

## Constraints / Guardrails
- This rule applies **only** when `remote_attendees` and `large_meeting` are both true.
- Breakout-group device configuration is handled by the shared skill when `breakout_groups` is true.
- Other attributes (e.g., `training`) may require additional device adjustments, which are handled in separate skills.

## Output
- Final on-list containing **all devices except y** (and excluding **d**, **x**, **y** if `breakout_groups` is true).
