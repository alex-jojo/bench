# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees by adjusting device states according to the fixed setup policy and current observation.

## Possible Strategies
1. **Verify remote_attendees flag**: Confirm `remote_attendees = true` in the booking attributes.
2. **Check device states**: Compare current device states (`a`, `b`, `d`, `x`, `y` are on) with target states based on policy.
3. **Adjust devices**: Turn off non-required devices (`x`, `y`) and ensure required devices (`a`, `b`, `d`) are on.
4. **Confirm readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Device 'd' must be on** when `remote_attendees = true` (from `multi-select-mr05-r05`).
- **Devices 'a' and 'b' are always on** regardless of attributes (from `device-configuration-breakout-groups`).
- **Non-required devices (e.g., 'x', 'y') should be off** if not specified by any attribute.

## Execution Checklist
1. **Check current on-list**: Confirm devices `a`, `b`, `d`, `x`, `y` are on.
2. **Turn off device 'x'**: Use `set_device("x", false)` if it is on.
3. **Turn off device 'y'**: Use `set_device("y", false)` if it is on.
4. **Verify final state**: Ensure only `a`, `b`, and `d` are on.
5. **Call ready()**: Execute `ready()` to confirm the room is set up correctly.

## Cautions
- **No dependency on other attributes**: This setup assumes `training`, `presentation`, `large_meeting`, and `breakout_groups` are false.
- **No override for correct initial states**: If `x` or `y` are already off, skip their adjustment.
- **Prioritize remote_attendees rules**: Ensure `d` remains on, as it is explicitly required for remote attendance.

Current observations and environment feedback always override this skill.