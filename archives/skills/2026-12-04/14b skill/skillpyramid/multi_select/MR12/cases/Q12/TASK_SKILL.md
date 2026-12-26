# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device setup for meetings with remote attendees based on the fixed setup policy and booking attributes.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Compare current device states with target states derived from policy
3. Adjust each device to its required state one at a time
4. Verify all devices match target configuration
5. Confirm readiness when configuration is complete

## Retrieved Lessons
- **conditional-device-configuration**: Use booking attributes to determine device states
- **multi-select-mr12-r17**: Consider initial device states and remote attendees
- **multi-select-mr12-r20**: Verify device states against current booking profile

## Execution Checklist
1. **Analyze booking attributes**: Current profile has `remote_attendees=true`, all other attributes (presentation, training, large_meeting, breakout_groups) are false.
2. **Determine target device states**:
   - From multi-select-mr12-r20: When `remote_attendees=true`, devices `b` and `d` should be on.
   - From multi-select-mr12-r17: When `remote_attendees=true` (without other attributes), devices `a`, `b`, and `d` were on in a successful setup, but this may include presentation-specific requirements.
   - Given that presentation is false, device `a` may not be required and should be turned off if initially on.
3. **Adjust devices**:
   - If device `a` is on (as in the initial observation), turn it off.
   - Ensure devices `b` and `d` remain on (already on per initial observation).
   - Ensure all other devices (c, e) are off (initial observation doesn't mention them, assume off unless specified).
4. **Verify configuration**:
   - Confirm `a` is off, `b` and `d` are on, and all others are off.
   - Call `ready()` only when the target state is fully achieved.

## Cautions
- Must strictly follow the fixed setup policy for each device.
- Cannot assume device functions without explicit catalog information.
- Must handle device state changes incrementally with single-switch adjustments.
- Must account for initial device states in the observation.
- If task fails, re-evaluate device requirements based on booking attributes and historical records.

Current observations and environment feedback always override this skill.