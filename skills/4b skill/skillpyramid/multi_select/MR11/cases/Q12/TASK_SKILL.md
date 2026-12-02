# Device Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room based on booking attributes, ensuring devices are on/off according to attribute combinations and the venue's policy.

## Possible Strategies
1. Identify devices required for remote_attendees (true) and other attributes (all false except remote_attendees).
2. Check current device states against policy rules.
3. Adjust switches to match the target configuration.
4. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Use attribute combinations to determine device states.
- **multi-select-mr11-r01**: When breakout_groups is true, devices a, b, f are on; d and x are off. (Not applicable here as breakout_groups is false.)
- **multi-select-mr11-r17**: Remote_attendees true requires devices a, b, d, c, e to be on. (But presentation is false, so this may not apply directly.)
- **multi-select-mr11-r08**: Training and large_meeting true require a, b to be on. (Not applicable here as training and large_meeting are false.)

## Execution Checklist
1. **Check current device states**: a, b, d are on.
2. **Determine required devices**:
   - remote_attendees is true → devices a and b are required (as per multi-select-mr11-r17, though presentation is false).
   - d is not required here (since breakout_groups is false and large_meeting is false).
3. **Adjust devices**:
   - Turn off device d (currently on) as it is not required.
4. **Call `ready()`** once all required devices are on (a, b) and others are off (d).

## Cautions
- Ensure device mappings align with the venue's policy.
- Avoid over-setting devices if initial states are correct.
- If d is initially on but not required, turning it off is necessary to match the target state.
- Verify that no other devices (e.g., c, e) are required based on the booking attributes.