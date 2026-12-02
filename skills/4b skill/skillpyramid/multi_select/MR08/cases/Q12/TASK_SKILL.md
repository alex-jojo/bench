# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring required devices are on and unnecessary devices are off.

## Possible Strategies
1. **Identify required devices** based on booking attributes (remote_attendees, training, large_meeting, breakout_groups).
2. **Adjust switches** to match the target state.
3. **Call ready()** when all devices are correctly configured.

## Retrieved Lessons
- **remote_attendees: true** → Devices `d`, `x`, and `e` must be on (from multi-select-mr08-r10 and r06).
- **breakout_groups: false** → No devices related to breakout groups (from multi-select-mr08-r09).
- **training: false** → Devices `a` and `b` are not required (from multi-select-mr08-r12).
- **large_meeting: false** → No devices related to large meetings (from multi-select-mr08-r12).

## Execution Checklist
1. **Check device `a`**: Turn off if not required (training is false).
2. **Check device `b`**: Turn off if not required (training is false).
3. **Check device `e`**: Turn on if required (remote_attendees is true).
4. **Check device `y`**: Turn off if not required (breakout_groups is false).
5. **Call ready()** once all devices are correctly configured.

## Cautions
- Ensure no device is toggled unnecessarily. Verify device functions match the booking's remote_attendees requirement.
- If all switches start correct, call ready immediately. Reserve one call to finish.
- Current observations and environment feedback always override this skill.