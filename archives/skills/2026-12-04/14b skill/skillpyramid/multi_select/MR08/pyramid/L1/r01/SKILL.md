---
name: multi-select-mr08-r01
description: |
  Apply breakout-groups-device-f-on rule and handle other device considerations.
---

# Multi-Select MR08 R01

## Purpose
Handle device configuration for breakout groups and other booking-specific requirements.

## When to Use
When managing room setup for bookings with breakout groups or other attributes requiring device adjustments.

## Inputs / Expected Context
- Booking attributes including `breakout_groups`, `large_meeting`, `training`, `remote_attendees`, and `presentation`.
- Initial device state from observation.

## Workflow
1. [reuse skill: breakout-groups-device-f-on | when: breakout_groups is true | provides: device f on]
2. Evaluate other booking attributes (e.g., `large_meeting`, `training`) to determine additional device requirements.
3. Adjust devices `d` and `x` based on observed patterns (turn off when not needed).
4. Verify all required devices are on and others are off using `ready()`.

## Verification
- Device `f` must be on if `breakout_groups` is true.
- Devices `d` and `x` must be off unless required by other attributes.
- Final on-list must match target state for all devices.

## Constraints / Guardrails
- Only applies to bookings with `breakout_groups: true` or other tested attributes.
- Does not override rules for untested attributes like `remote_attendees` or `presentation`.
- Assumes initial state may require modification based on observed patterns.

## Output
Final room configuration with devices in correct on/off state based on booking attributes.
