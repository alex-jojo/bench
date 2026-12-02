# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring all required devices are on and others are off based on the venue's fixed setup policy.

## Possible Strategies
1. Analyze booking attributes (remote_attendees, large_meeting, etc.)
2. Determine required device states per policy rules
3. Adjust switches to match target states
4. Confirm room readiness with final check

## Retrieved Lessons
- **Device 'd' must be on** when `remote_attendees` is true (confirmed in R05, where turning it on earned a reward).
- **Device 'c' must be on** when `remote_attendees` is true (confirmed in R14, where turning it on earned a reward).
- **Device 'f' must be off** when `breakout_groups` is false (observed in R05 where it remained off).
- **Device 'x' must be off** when `breakout_groups` is false (inferred from R05 and R19 where it was off).

## Execution Checklist
1. **Check if `remote_attendees` is true** (it is).
2. **Ensure device 'd' is on** (already on in initial state).
3. **Ensure device 'c' is on** (not in initial state; requires action).
4. **Ensure device 'f' is off** (already off in initial state).
5. **Ensure device 'x' is off** (already off in initial state).
6. **Call `ready()`** when all required devices are in the correct state.

## Cautions
- Assumes policy rules are consistent; may need manual override for unknown devices.
- If `large_meeting` or `training` attributes change, additional devices may need adjustment.
- Verify device 'c' is part of the device catalog before attempting to turn it on.
Current observations and environment feedback always override this skill.