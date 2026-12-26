# Room Setup for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session based on booking attributes and device requirements, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Use booking attributes (training: true, remote_attendees: false, breakout_groups: false) to determine which devices must be on.
2. **Adjust Device States**: Turn on devices required by the training attribute (e.g., b, d) and turn off devices not required (e.g., f, y).
3. **Confirm Readiness**: Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Training (true)**: Devices `b` and `d` must be on (as per multi-select-mr03-r11).
- **Remote Attendees (false)**: Devices `f` and `y` must be off (as per multi-select-mr03-r11).
- **Policy**: Devices are required based on up to two attributes; others remain in their initial state.

## Execution Checklist
- **Check Booking Attributes**: Confirm `training: true`, `remote_attendees: false`, `breakout_groups: false`.
- **Adjust Devices**:
  - Turn on `b` and `d` if they are off.
  - Turn off `f` and `y` if they are on.
- **Verify Final State**: Ensure only required devices are on and others are off.
- **Call `ready()`**: Once all adjustments are complete and the room meets the target state.

## Cautions
- **Device Catalog**: Ensure all devices mentioned in the policy are accounted for.
- **Initial State**: Do not assume devices not explicitly tied to attributes are off; verify their initial state.
- **Policy Compliance**: Only adjust devices based on the fixed policy and booking attributes. Do not infer additional requirements beyond the provided attributes.