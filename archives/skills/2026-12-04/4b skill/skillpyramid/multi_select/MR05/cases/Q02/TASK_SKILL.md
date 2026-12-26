# Device Configuration Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) and ensure all required devices are on while others are off.

## Possible Strategies
1. **Attribute Mapping**: Identify devices required by the booking attributes. Devices are required by at most two attributes (e.g., presentation + breakout_groups).
2. **Policy Application**: Set devices to "on" for required attributes and "off" for non-required ones, following the venue policy.
3. **Validation**: Confirm the final device state matches the target configuration using `ready()`.

## Retrieved Lessons
- **Presentation (true)**: Devices like `a`, `b`, and `e` are required to be on.
- **Remote_attendees (false)**: No additional device requirements beyond presentation.
- **Breakout_groups (false)**: No device requirements for smaller groups.
- **Large_meeting (false)**: No device requirements for large groups.
- **Training (false)**: No device requirements for training sessions.

## Execution Checklist
1. **Check Current State**: The room starts with devices `a`, `b`, `d`, and `e` on.
2. **Adjust Devices**:
   - **Device `b`**: Turn off (not required by any attributes).
   - **Device `d`**: Turn off (not required by any attributes).
   - **Device `e`**: Turn off (not required by any attributes).
3. **Confirm Configuration**: Ensure only device `a` is on.
4. **Finalize**: Call `ready()` to confirm the room is ready.

## Cautions
- Only adjust devices that are not required by the booking attributes.
- Ensure no device is required by more than two attributes.
- If all switches start correct, the room can succeed with zero process points.
- Always call `ready()` exactly once to finalize the configuration.