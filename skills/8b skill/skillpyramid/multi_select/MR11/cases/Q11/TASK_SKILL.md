# Device Enablement by Attribute

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting based on attributes like large_meeting, remote_attendees, breakout_groups, presentation, and training. Enable devices sequentially and confirm room readiness.

## Possible Strategies
1. **Identify Required Devices**: 
   - **Video conferencing terminal (d)**: Required for remote_attendees = true.
   - **Main lighting (a)**: Required for large_meeting = true.
   - **Door occupancy sign (b)**: Required for large_meeting = true.
   - **Shared whiteboard link (f)**: Required for breakout_groups = true.
   - **Projector (c)**: Required for presentation = true.
   - **Lectern amplification (e)**: Required for presentation = true (as per historical evidence).

2. **Enable Devices Sequentially**: 
   - Use `enable_device(device)` for each required ID in the order: d, a, b, f, c, e.

3. **Confirm Readiness**: 
   - Call `ready()` after enabling all required devices.

## Retrieved Lessons
- **multi-select-mr11-r06**: Confirms d, b, a, f are required for large_meeting, remote_attendees, and breakout_groups.
- **multi-select-mr11-r16**: Highlights c (projector) and e (lectern amplification) as critical for presentations, even in training sessions.
- **multi-select-mr11-r05**: Shows d, a, b, f are standard for training with breakout groups and remote attendees.

## Execution Checklist
- **Check Attributes**: Ensure `large_meeting`, `remote_attendees`, `breakout_groups`, `presentation`, and `training` are all true.
- **Enable Devices**: 
  - Call `enable_device("d")` for video conferencing terminal.
  - Call `enable_device("a")` for main lighting.
  - Call `enable_device("b")` for door occupancy sign.
  - Call `enable_device("f")` for shared whiteboard link.
  - Call `enable_device("c")` for projector (presentation).
  - Call `enable_device("e")` for lectern amplification (presentation).
- **Confirm Readiness**: Call `ready()` after all devices are enabled.

## Cautions
- **Avoid Over-Enabling**: Ensure no extraneous devices are activated (e.g., decorative lights (y) or background music (x) are not required here).
- **Attribute Dependencies**: Verify devices are enabled based on their associated attributes, not assumptions.
- **Policy Compliance**: Follow the fixed setup policy strictly; no device should be enabled unless explicitly required by attributes.

Current observations and environment feedback always override this skill.