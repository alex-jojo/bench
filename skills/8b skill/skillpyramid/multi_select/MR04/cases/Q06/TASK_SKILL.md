# Device Requirements for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and remote attendees, ensuring compliance with the venue's fixed setup policy.

## Possible Strategies
1. Enable Video conferencing terminal (d) for remote attendees
2. Enable Shared whiteboard link (f) for breakout groups
3. Activate Main lighting (a) via standard setup
4. Optionally enable Door occupancy sign (b) to indicate room use

## Retrieved Lessons
- From device-requirements-training-remote-breakout: Remote attendees require video conferencing terminal (d), breakout groups require shared whiteboard link (f), and main lighting (a) is always required
- From device-setup-presentations-remote: Main lighting (a) is essential for visibility
- From device-requirements-large-meeting: Remote attendees necessitate video conferencing terminal (d)

## Execution Checklist
- Enable device d (Video conferencing terminal) for remote_attendees = true
- Enable device f (Shared whiteboard link) for breakout_groups = true
- Activate device a (Main lighting) via standard setup
- (Optional) Enable device b (Door occupancy sign) if room usage indication is needed
- Call ready() to confirm setup

## Cautions
- Avoid enabling projector (c) or lectern amplification (e) as presentation = false
- Do not include background music (x) without explicit requirement
- Verify all devices are enabled in the on-list before final confirmation
- The Door occupancy sign (b) is optional and depends on room usage policies

Current observations and environment feedback always override this skill.