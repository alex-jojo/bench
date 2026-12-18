# Device Requirements for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configures essential devices for large meetings based on the fixed setup policy, ensuring compliance with attribute-based requirements.

## Possible Strategies
1. Enable main lighting (a) for visibility in large spaces
2. Activate door occupancy sign (b) to manage room access for large groups
3. Verify no other devices are required based on current attribute values

## Retrieved Lessons
- Main lighting (a) is always required for large meetings
- Door occupancy sign (b) is mandatory when large_meeting = true
- Video conferencing terminal (d), projector (c), and lectern amplification (e) are only required for specific combinations involving remote attendees, presentations, or training
- Shared whiteboard link (f) and decorative elements (y) are excluded by policy

## Execution Checklist
- Enable device 'a' (Main lighting) for foundational illumination
- Enable device 'b' (Door occupancy sign) to indicate room availability
- Call ready() to confirm configuration

## Cautions
- Avoid enabling devices for unused attributes (e.g., remote_attendees = false)
- Do not activate training-specific devices (e) when training = false
- Ensure no extra devices are enabled beyond the required set
- Verify the on-list contains exactly 'a' and 'b' before final confirmation

Current observations and environment feedback always override this skill.