# Room Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large meeting by applying fixed setup policies based on booking attributes and adjusting device states accordingly.

## Possible Strategies
1. **Identify required devices for large_meeting=true profile** using policy rules.
2. **Compare with current on-list** [c, e, f, y].
3. **Adjust switches** for mismatched devices while preserving initial correct settings.
4. **Confirm readiness** when all required devices are on and others are off.

## Retrieved Lessons
- **Device 'c' is likely required** for large meetings (initially on, no evidence to turn off).
- **Devices 'e', 'f', 'y' may need to be off** based on historical patterns where they were turned off during large meetings.
- **No explicit rules** for large_meeting alone, but inferred from related skills (e.g., multi-select-mr09-r03, room-setup-large-training-remote).

## Execution Checklist
1. **Check if 'e', 'f', 'y' should be off** (based on historical patterns where they were turned off during large meetings).
2. **Turn off 'e', 'f', 'y'** if they are on (initial state: on).
3. **Ensure no other devices are on** (e.g., 'a', 'b', 'd' may need to be on if required by policy).
4. **Call ready()** when all required devices are on and others are off.

## Cautions
- **No explicit rules** for large_meeting alone; inferred actions may not align with all policies.
- **Avoid turning off devices** that are explicitly required by other attributes (e.g., breakout_groups).
- **Reserve one call** to finalize with `ready()` after adjustments.