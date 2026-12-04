# Meeting Room Setup with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a booking with no active attributes (presentation, remote_attendees, training, large_meeting, breakout_groups all false).

## Possible Strategies
- Turn off all devices since no attributes require them to be on.
- Confirm readiness only after all non-required devices are off.

## Retrieved Lessons
- breakout-groups-activate-a-b: Device state logic for breakout groups (not applicable here as breakout_groups is false).
- multi-select-mr10-r11: Device state adjustments for meetings (no attributes active).
- multi-select-mr10-r06: Room setup with device state checks (no attributes active).

## Execution Checklist
1. Verify current on-list: Devices a, b, d, e are on.
2. Since no booking attributes are active, all devices must be off.
3. Turn off device a using set_device("a", false).
4. Turn off device b using set_device("b", false).
5. Turn off device d using set_device("d", false).
6. Turn off device e using set_device("e", false).
7. Confirm on-list is empty after all devices are off.
8. Call ready() to confirm the room is ready.

## Cautions
- Assumes no device is always-on unless explicitly required by attributes.
- Requires explicit policy validation for edge cases (e.g., devices that might be always-on).
- If any device starts in the wrong state, it must be set to off.

Current observations and environment feedback always override this skill.