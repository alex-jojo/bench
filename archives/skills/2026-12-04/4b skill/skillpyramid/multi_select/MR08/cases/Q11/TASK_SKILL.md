# Room Setup for Training, Large Meeting, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session with large group and breakout format, considering remote attendees and presentation needs. Ensure all required devices are on and others are off, then confirm readiness.

## Possible Strategies
1. **Attribute Analysis**: Identify which booking attributes (training, large_meeting, breakout_groups, presentation, remote_attendees) are true.
2. **Policy Mapping**: Apply the venue's fixed policy to determine which devices must be on/off based on attribute combinations.
3. **Device Adjustment**: Sequentially turn devices on/off as needed, ensuring each device is set to its target state.
4. **Final Verification**: Confirm all required devices are on and others are off, then call `ready()`.

## Retrieved Lessons
- **Training and large_meeting**: Devices `a` (projector/microphone) and `b` (audio equipment) are required for training sessions.
- **Remote attendees**: Devices `d` and `e` (remote access devices) are required for remote attendees.
- **Presentation**: Devices `a` and `c` (presentation equipment) are required.
- **Breakout groups (false)**: Devices `x` and `y` are not required and should be off.

## Execution Checklist
1. **Check and turn off devices x and y** if they are on (they are initially on, so this step is required).
2. **Check and turn on device a** if it is off (required for training and presentation).
3. **Check and turn on device b** if it is off (required for training).
4. **Check and turn on device c** if it is off (required for presentation).
5. **Check and turn on device d** if it is off (required for remote attendees).
6. **Check and turn on device e** if it is off (required for remote attendees).
7. **Call `ready()`** once all required devices are on and non-required devices are off.

## Cautions
- **Device x and y**: These are not required in this booking configuration and must be explicitly turned off.
- **Device c**: Required for presentation, but its necessity is not explicitly tied to any attribute in the policy.
- **Device f**: Explicitly turned off in the policy, but not part of the current on-list.
- **Policy consistency**: Ensure no device is left in an incorrect state, and only one `ready()` call is made.
- **Environment feedback**: Current observations and feedback always override the skill's instructions.