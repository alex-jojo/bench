# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on meeting size, type, and attendance attributes, ensuring all required devices are enabled before confirming readiness.

## Possible Strategies
1. Enable foundational large-meeting devices (main lighting and door occupancy sign) as defaults.
2. Add training-specific devices based on session requirements, prioritizing attributes like `training` and `large_meeting`.
3. Avoid enabling devices not explicitly required by attributes or policies.

## Retrieved Lessons
- **Large Meeting Foundational Devices**: Always enable `a` (Main lighting) and `b` (Door occupancy sign) when `large_meeting = true` (from `large-meeting-foundational-devices`).
- **Training Requirements**: Enable `e` (Lectern amplification) for `training = true` and `large_meeting = true` (from `device-requirements-training-presentation-remote`).
- **Avoid Unnecessary Devices**: Do not enable `c` (Projector), `d` (Video conferencing terminal), or `f` (Shared whiteboard link) unless explicitly required by attributes like `presentation` or `remote_attendees`.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for all large meetings.  
   - Action: `enable_device("a")`  
2. **Enable Door Occupancy Sign (b)**: Required for all large meetings.  
   - Action: `enable_device("b")`  
3. **Enable Lectern Amplification (e)**: Required for training sessions with large meetings.  
   - Action: `enable_device("e")`  
4. **Confirm Readiness**:  
   - Action: `ready()`  

## Cautions
- **Do not assume device requirements**: Follow explicit policy and reference material, not device names.  
- **Avoid enabling unnecessary devices**: Devices like `c`, `d`, or `f` yield zero reward and should be omitted unless required by attributes.  
- **Prioritize large-meeting defaults**: Always enable `a` and `b` when `large_meeting = true`, even if other attributes are false.  

Current observations and environment feedback always override this skill.