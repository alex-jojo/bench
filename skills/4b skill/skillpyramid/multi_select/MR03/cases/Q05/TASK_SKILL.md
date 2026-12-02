# Room Setup for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees, ensuring devices are set according to the venue's policy and booking attributes.

## Possible Strategies
1. **Analyze Booking Attributes**: Identify which attributes (e.g., remote_attendees) are true and map them to device requirements.
2. **Apply Policy**: Use the venue's policy to determine which devices should be on/off based on up to two attributes.
3. **Adjust Device States**: Toggle devices to match the target state derived from the attributes and policy.
4. **Confirm Readiness**: Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Remote attendees (true)**: Devices `a` and `x` are required based on the initial state and policy.
- **Policy constraints**: Devices are only required if influenced by up to two attributes. Other devices remain in their initial state.
- **Initial state**: Devices `a` and `x` are already on, matching the target state for remote_attendees.

## Execution Checklist
- **Check Attributes**: Confirm `remote_attendees` is true and others are false.
- **Verify Devices**: Ensure `a` and `x` are on (as per policy and initial state).
- **Call ready()**: If all required devices are on and others are off, finalize with `ready()`.

## Cautions
- **No device changes**: If initial state already matches policy, no toggling is needed.
- **Policy adherence**: Only adjust devices based on attributes; do not force changes beyond policy.
- **Environment feedback**: Always override assumptions with current observations.

Current observations and environment feedback always override this skill.