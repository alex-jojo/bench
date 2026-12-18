# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room with the correct devices based on event attributes and venue policy, ensuring all required devices are enabled before confirming room readiness.

## Possible Strategies
1. Enable foundational devices for large meetings
2. Verify no additional devices are required based on secondary attributes
3. Confirm room readiness with final device enablement

## Retrieved Lessons
- Large meetings always require main lighting (a) and door occupancy sign (b) as core requirements
- Other devices like projector (c), video conferencing terminal (d), and shared whiteboard link (f) are only needed if their specific attributes are true
- Training sessions require additional devices beyond large meeting defaults
- Remote attendees require video conferencing terminal (d)
- Breakout groups require shared whiteboard link (f)
- Presentation requires projector (c) and lectern amplification (e)
- Large meeting defaults (a, b) are applied when large_meeting = true

## Execution Checklist
1. Check if large_meeting = true (current profile confirms this)
2. Enable main lighting (a) for visibility in large spaces
3. Enable door occupancy sign (b) to indicate room usage for large groups
4. Verify no other attributes (presentation, remote_attendees, training, breakout_groups) are true
5. Confirm no additional devices are required based on current profile
6. Call ready() to confirm room readiness

## Cautions
- Do not enable devices for attributes that are explicitly false (presentation, remote_attendees, training, breakout_groups)
- Large meeting defaults (a, b) are always required when large_meeting = true
- The reward system will validate device necessity through observation.rewards
- Never assume device requirements based on name alone - follow the policy strictly

Current observations and environment feedback always override this skill.