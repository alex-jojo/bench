# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices based on the booking attributes: breakout_groups, presentation, remote_attendees, and verify that the final state matches the policy requirements.

## Possible Strategies
1. Map booking attributes to device requirements using the policy guidelines.
2. Check if the current device states align with the required attributes.
3. Adjust devices as needed to match the target state.
4. Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr07-r08**: Devices a, b, d, e are on for training and large meetings, but in this case, training is false and large_meeting is false. Breakout groups and remote attendees are the primary factors.
- **multi-select-mr07-r05**: Breakout groups (true) and remote attendees (true) require devices a, b, d, e to be on. Presentation (true) also supports device d.
- **multi-select-mr07-r01**: Breakout groups (true) require devices a, b, and f to be on, but f is off in the current setup, which aligns with the policy.

## Execution Checklist
1. **Check current device states**: Devices a, b, d, e are on; f is off (matches initial observation).
2. **Verify attribute requirements**:
   - **Breakout groups (true)**: Devices a, b, d, e are on (required for collaborative settings).
   - **Presentation (true)**: Device d is on (projector/screen).
   - **Remote attendees (true)**: Devices a and b are on (remote access tools).
   - **Training (false)**: No training devices are required.
   - **Large meeting (false)**: No large-scale devices are needed.
3. **Confirm no unnecessary devices are on**: Device f is off (not required for breakout groups or remote attendees).
4. **Call `ready()`**: All required devices are on, and others are off.

## Cautions
- Ensure no device is toggled beyond policy constraints (e.g., f is not required for breakout groups).
- Verify device states after each adjustment to avoid overwriting correctly configured devices.
- If any device is initially incorrect, adjust it according to the policy but only if it aligns with the booking attributes.
- Do not assume devices not explicitly tied to attributes are required; follow the policy strictly.

Current observations and environment feedback always override this skill.