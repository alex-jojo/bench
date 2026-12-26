# Meeting Room Setup Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using a fixed policy.

## Possible Strategies
1. Evaluate each device against the booking's attributes using a fixed policy
2. Enable only devices explicitly required by the current attribute configuration
3. Confirm readiness after enabling required devices

## Retrieved Lessons
- **device-requirement-attributes**: Main lighting (a) is always required regardless of other attributes. Video conferencing terminal (d) is required if remote_attendees is true. Projector (c) is required if presentation is true. Shared whiteboard link (f) is required if breakout_groups is true. Lectern amplification (e) is required if training is true. Door occupancy sign (b) is required if large_meeting is true.
- **multi-select-mr12-r20**: In scenarios with large_meeting=true, devices a, b, and e were enabled successfully. This supports the rule that main lighting is always required, and door occupancy sign is conditionally required based on large_meeting.

## Execution Checklist
1. Parse booking attributes from initial observation:
   - presentation: false
   - remote_attendees: false
   - training: false
   - large_meeting: false
   - breakout_groups: false

2. Map attributes to device requirements:
   - Enable **a (Main lighting)**: Always required per device-requirement-attributes
   - Do not enable **b (Door occupancy sign)**: large_meeting is false
   - Do not enable **c (Projector)**: presentation is false
   - Do not enable **d (Video conferencing terminal)**: remote_attendees is false
   - Do not enable **e (Lectern amplification)**: training is false
   - Do not enable **f (Shared whiteboard link)**: breakout_groups is false

3. Enable required devices sequentially:
   - Call `enable_device("a")`

4. Confirm readiness:
   - Call `ready()` after enabling all required devices

## Cautions
- Do not assume device requirements based on device names alone (e.g., "projector" does not automatically imply presentation is true)
- The fixed policy may require devices even when attributes appear unrelated
- All devices start off and must be enabled explicitly
- Extra devices (e.g., enabling d when remote_attendees is false) will cause task failure

Current observations and environment feedback always override this skill.