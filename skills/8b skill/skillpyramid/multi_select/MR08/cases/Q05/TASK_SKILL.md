# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup with remote attendees based on policy and attribute analysis.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Verify no other devices are required based on attribute values
3. Confirm the room is ready with the correct device configuration

## Retrieved Lessons
- The video-conferencing-terminal-for-remote-attendees skill mandates enabling device d when remote_attendees = true
- The multi-select-mr08-r15 skill confirms that devices c (projector) and e (lectern amplification) are only required for training sessions
- The policy explicitly states not to assume device requirements based on names alone

## Execution Checklist
1. Enable device `d` (Video Conferencing Terminal) using enable_device("d")
2. Verify no other devices are required based on current attributes:
   - training = false → exclude projector (c) and lectern amplification (e)
   - large_meeting = false → exclude main lighting (a) and door occupancy sign (b)
   - breakout_groups = false → exclude shared whiteboard link (f)
   - presentation = false → exclude projector (c) and decorative lights (y)
3. Call ready() to confirm the room is configured correctly

## Cautions
- Do not enable devices not explicitly required by the attributes
- Avoid assuming requirements based on device names
- Ensure no extra devices are enabled that could cause task failure
- Follow the policy's emphasis on strict adherence to provided reference material

Current observations and environment feedback always override this skill.