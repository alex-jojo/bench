# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with remote attendees (`remote_attendees`:true) based on the fixed setup policy, ensuring required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes to determine required device states
2. Adjust each device to its target state based on policy rules
3. Verify all required devices are on and others are off
4. Confirm readiness with `ready()` call

## Retrieved Lessons
- **breakout-group-device-control**: Ensures devices **a** and **b** are on when `breakout_groups` is true, and all other devices are off. This forms the core logic for device state management.
- **multi-select-mr02-r05**: Extends breakout-group setup by enabling additional devices (`d`, `e`, `f`) when both `remote_attendees` and `breakout_groups` are true. Though `breakout_groups` is false here, it highlights the importance of checking for remote attendee requirements.
- **multi-select-mr02-r16**: Provides a workflow for activating devices **a, b, c, d** when `presentation` and `remote_attendees` are true. While `presentation` is false in this case, it shows how remote attendee requirements can influence device states.

## Execution Checklist
1. **Analyze booking attributes**: Confirm `remote_attendees` is true and other attributes (`presentation`, `training`, `large_meeting`, `breakout_groups`) are false.
2. **Determine device requirements**:
   - Based on the fixed setup policy, evaluate which devices should be on/off.
   - Consider that `remote_attendees` may require specific devices (e.g., video conferencing, screens).
3. **Adjust devices**:
   - Turn on required devices (e.g., **a**, **b** for core functionality).
   - Turn off non-required devices (e.g., **d**, **x**, **y** if not needed for remote attendees).
4. **Verify state**:
   - Ensure only required devices are on.
   - Use `ready()` to confirm the room is ready.

## Cautions
- Policy rules may depend on combinations of attributes not explicitly stated, requiring careful state verification.
- Avoid incorrect device toggles by ensuring each change aligns with the setup policy.
- If uncertain about device requirements, prioritize turning off non-critical devices (e.g., **d**, **x**, **y**) and leaving core devices (**a**, **b**) on.

Current observations and environment feedback always override this skill.