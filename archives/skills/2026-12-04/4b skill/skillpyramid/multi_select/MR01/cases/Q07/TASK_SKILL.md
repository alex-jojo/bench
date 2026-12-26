# Room Setup for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session based on booking attributes (training: true, remote_attendees: false, large_meeting: false, breakout_groups: false) and initial device states.

## Possible Strategies
1. **Attribute Analysis**: Identify devices required by training (true) and other attributes.
2. **Device Rules**: Apply the policy that each device is on/off based on at most two attributes.
3. **State Adjustment**: Turn devices on/off according to the policy, ensuring all required devices are on and others are off.
4. **Final Verification**: Confirm the final state matches the target state using `ready()`.

## Retrieved Lessons
- **room-setup-policy-based-on-booking-attributes**: Training requires devices `a`, `c`, and `e` to be on. Breakout groups (false) and large meeting (false) do not affect this.
- **multi-select-mr01-r20**: Training explicitly requires `a`, `c`, and `e` to be on. Devices `f` and `y` are turned off as they are not tied to attributes.

## Execution Checklist
1. **Check device `a`**: If off, set it to on (required for training).
2. **Check devices `f` and `y`**: If on, set them to off (not required by attributes).
3. **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- Only toggle devices explicitly required by attributes (training, breakout_groups, etc.).
- If all switches start correct, the room can succeed with zero process points.
- Ensure no device is toggled unnecessarily; only adjust devices that are initially incorrect.
- The final `ready()` call must be reserved for the last step.