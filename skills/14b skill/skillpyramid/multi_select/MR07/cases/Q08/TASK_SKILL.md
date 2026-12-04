# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting using attribute-based rules, ensuring only required devices are on.

## Possible Strategies
1. Evaluate the large_meeting attribute as the primary determinant for device states.
2. Check for secondary attribute dependencies (e.g., breakout_groups, training) that might influence device states.
3. Turn off devices not required by the policy for large_meeting.

## Retrieved Lessons
- **attribute-based-device-configuration**: Use combinations of up to two booking attributes to determine device states. For example, if breakout_groups and large_meeting are both true, devices a, b are on and e, y are off.
- **multi-select-mr07-r13**: When training and breakout_groups are true, devices b, c, e, f are on. This suggests that devices like e and f are commonly required for group activities.
- **multi-select-mr07-r04**: When large_meeting is true, devices e and f remain on. This indicates that e and f are likely required for large meetings.

## Execution Checklist
1. **Initial State Check**: Confirm the current on-list is [c, e, f, y].
2. **Apply Large Meeting Rules**: 
   - Based on retrieved skills, devices e and f are likely required for large meetings.
   - Device c and y may not be required and should be turned off.
3. **Adjust Devices**:
   - Turn off device c (if not required by large_meeting).
   - Turn off device y (if not required by large_meeting).
4. **Verify Final State**: Ensure only required devices (e, f) are on, and others (c, y) are off.
5. **Call Ready**: Confirm the room is ready by calling ready().

## Cautions
- Requires explicit device-attribute mappings not provided in the task; assumptions are based on provisional skills.
- Breakout_groups being false may affect secondary device requirements, but no direct rules are available for large_meeting alone.
- If task_success is false, re-evaluate device states based on other attributes or check for unaccounted devices.

Current observations and environment feedback always override this skill.