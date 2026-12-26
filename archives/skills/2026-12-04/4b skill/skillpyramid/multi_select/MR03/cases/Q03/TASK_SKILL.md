# Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with breakout groups and presentation requirements, ensuring devices are set according to the venue's policy and booking attributes.

## Possible Strategies
1. **Analyze Booking Attributes**: Identify required devices for breakout groups and presentation.
2. **Apply Policy Rules**: Determine which devices should be on based on up to two attributes (breakout groups and presentation).
3. **Verify Device States**: Confirm that all required devices are on and non-essential devices are off.
4. **Finalize Setup**: Call `ready()` when the configuration matches the target state.

## Retrieved Lessons
- **Device Configuration Based on Attributes**: Devices are determined by up to two attributes (e.g., breakout groups and presentation).
- **Breakout Groups and Presentation**: Devices like `a`, `b`, `d`, and `e` are required for collaborative tools and presentation equipment.
- **Initial State Validation**: If the starting state matches the target, call `ready()` immediately.

## Execution Checklist
- **Check Booking Attributes**: Confirm `breakout_groups: true` and `presentation: true`.
- **Identify Required Devices**: Based on policy, devices `a`, `b`, `d`, and `e` are required.
- **Verify Device States**: Devices `a`, `b`, `d`, and `e` are already on, matching the target state.
- **Call ready()**: Since the initial state matches the target, no changes are needed. Call `ready()` to confirm the room is ready.

## Cautions
- **Initial State Matching**: If the starting state already matches the target, no device toggling is required.
- **Policy Compliance**: Ensure no device is forced on/off beyond the defined attributes.
- **Environment Feedback**: Always prioritize current observations over pre-defined configurations.

Current observations and environment feedback always override this skill.