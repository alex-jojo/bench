# Conditional Room Configuration for Large Training Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the fixed setup policy for large meetings with training sessions.

## Possible Strategies
1. Use booking attributes (large_meeting: true, training: true) to determine device requirements
2. Compare initial device states (c, e, f, y on) with target states
3. Adjust devices one at a time using set_device()
4. Confirm readiness with ready() when all devices match target states

## Retrieved Lessons
- The conditional-device-configuration skill provides the foundation for attribute-based device configuration
- The multi-select-mr12-r20 skill demonstrates how to handle initial device states in similar scenarios
- The multi-select-mr12-r12 skill indicates device c should be on when training is true
- The multi-select-mr12-r04 skill suggests devices e and y may need to be turned off when breakout_groups is false

## Execution Checklist
1. Evaluate device requirements using the fixed setup policy:
   - For large_meeting: true, training: true
   - Determine which devices should be on/off based on policy rules
2. Compare initial on-list (c, e, f, y) with calculated target states:
   - Device c: Required (training: true) - Already on
   - Devices e and y: May need to be turned off (based on breakout_groups: false)
   - Devices f: May need to be turned off (based on breakout_groups: false)
3. For each device requiring state change:
   a. Call set_device(device, target_state)
   b. Verify the change in the updated on-list
4. After all adjustments, call ready() to confirm the room is set up correctly
5. Ensure no more than 12 tool calls are made

## Cautions
- Always verify device states incrementally to avoid exceeding the call limit
- If a device is already in the correct state, do not attempt to change it
- The fixed setup policy may require devices to be on/off based on combinations of attributes
- If ready() fails, re-evaluate device states and make necessary adjustments

Current observations and environment feedback always override this skill.