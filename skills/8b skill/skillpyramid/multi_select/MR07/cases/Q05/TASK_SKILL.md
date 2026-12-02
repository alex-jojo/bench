# Setup Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a remote meeting by adjusting device states according to booking attributes and initial observation, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (remote_attendees: true, others: false)
2. Apply policy rules for remote_attendees:
   - Ensure devices required for remote participation are on
   - Turn off devices that conflict with remote attendance
3. Adjust devices from initial observation to target states
4. Verify all required devices are on and others are off

## Retrieved Lessons
- **Remote attendees require specific device states**: When `remote_attendees` is true, devices like `x` should be turned off (as seen in multi-select-mr07-r16). 
- **Device state validation**: Use the policy's rule that devices are required based on up to two attributes. For remote_attendees, this may involve turning off conflicting devices.
- **Initial state awareness**: The room starts with devices `a` and `x` on. Adjust these based on policy requirements.

## Execution Checklist
1. **Verify remote_attendees is true** in the booking attributes.
2. **Check device x**: 
   - If x is on (as in initial observation), turn it off using `set_device("x", false)`.
3. **Confirm device a** remains on (as it's already on and no conflicting rules apply).
4. **Ensure no other devices** are on unless required by other attributes (training, large_meeting, breakout_groups).
5. **Call ready()** when all required devices are on and others are off.

## Cautions
- Assumes the policy rules for remote_attendees are consistent with historical records (e.g., turning off device x).
- If device x is not listed in the catalog or the policy differs, adjust based on environment feedback.
- Reserve one call to finish with `ready()` after all adjustments.

Current observations and environment feedback always override this skill.