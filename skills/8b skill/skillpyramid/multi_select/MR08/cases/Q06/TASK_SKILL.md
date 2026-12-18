# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees and breakout groups by applying attribute-based device requirements.

## Possible Strategies
1. Enable **Video Conferencing Terminal (d)** for remote attendees
2. Always enable **Door Occupancy Sign (b)** 
3. Enable **Shared Whiteboard Link (f)** for breakout groups
4. Confirm room readiness with the ready() function

## Retrieved Lessons
- Use video conferencing terminal (d) when remote_attendees = true
- Always enable door occupancy sign (b)
- Enable shared whiteboard link (f) when breakout_groups = true
- Exclude projector (c) and lectern amplification (e) when presentation = false
- Do not enable background music (x) or decorative lights (y) for standard meetings

## Execution Checklist
- [ ] Enable Video Conferencing Terminal (d) for remote attendees
- [ ] Enable Door Occupancy Sign (b) always
- [ ] Enable Shared Whiteboard Link (f) for breakout groups
- [ ] Call ready() to confirm room readiness

## Cautions
- This configuration assumes standard meeting requirements
- Avoid enabling additional devices not specified in the policy
- Verify all devices are enabled before final confirmation
- The policy may differ from everyday expectations

Current observations and environment feedback always override this skill.