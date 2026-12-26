# Setup Meeting Room for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with breakout groups, large meetings, presentations, and remote attendees based on attribute-driven device requirements.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Enable projector (c) for presentation needs
3. Enable shared whiteboard link (f) for breakout group collaboration
4. Enable lectern amplification (e) for audio during training
5. Evaluate device requirements based on attribute combinations rather than device names

## Retrieved Lessons
- **enable-video-conferencing-for-remote-attendees**: Directly maps to remote_attendees attribute (device d required when true)
- **multi-select-mr10-r03**: Confirms e (lectern amplification) is required for training sessions with breakout groups
- **multi-select-mr10-r08**: Links presentation attribute to projector (c) activation

## Execution Checklist
1. Confirm remote_attendees = true → enable device d (video conferencing terminal)
2. Confirm presentation = true → enable device c (projector)
3. Confirm breakout_groups = true → enable device f (shared whiteboard link)
4. Confirm training = true → enable device e (lectern amplification)
5. Verify all required devices (d, c, f, e) are enabled
6. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based solely on device names (e.g., "main lighting" is not required unless explicitly tied to attributes)
- Avoid enabling devices not explicitly tied to the current attribute set (a, b, x, y are not required here)
- The fixed setup policy may require devices not intuitively connected to attributes
- Always verify against the exact attribute combination (training=true, breakout_groups=true, presentation=true, remote_attendees=true, large_meeting=true)

Current observations and environment feedback always override this skill.