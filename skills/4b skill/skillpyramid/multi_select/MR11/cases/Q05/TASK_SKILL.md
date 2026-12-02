# Device Setup for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with remote attendees (remote_attendees: true) based on booking attributes and current device states.

## Possible Strategies
1. Analyze booking attributes (remote_attendees: true, others: false) to determine required devices.
2. Adjust devices to target states based on attribute combinations.
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Map attributes to device requirements (e.g., remote_attendees → devices a and c).
- **multi-select-mr11-r20**: Remote attendees require devices a and c to be on, and x to be off.

## Execution Checklist
- **Check current device states**: a is on, x is on.
- **Verify required devices**: 
  - `a` is on (correct for remote_attendees).
  - `c` is off (must be turned on for remote_attendees).
  - `x` is on (must be turned off as it is not required by any attribute).
- **Set devices**: 
  - `set_device("c", true)` to turn on device c.
  - `set_device("x", false)` to turn off device x.
- **Confirm readiness**: Call `ready()` once all required devices are on and others are off.

## Cautions
- Avoid overcomplicating with unnecessary devices; ensure correct call count.
- If all switches start correct, the room can succeed with zero process points.
- Current observations and environment feedback always override this skill.