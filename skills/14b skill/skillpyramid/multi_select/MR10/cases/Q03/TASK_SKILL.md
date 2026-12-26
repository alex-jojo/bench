# Meeting Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups and presentations, using evidence from historical episodes and attribute-based policy.

## Possible Strategies
1. Enable Main Lighting (a) for general illumination
2. Enable Shared Whiteboard Link (f) for breakout group collaboration
3. Avoid enabling Projector (c) unless explicitly required by policy
4. Do not enable Video Conferencing Terminal (d) as remote_attendees is false
5. Do not enable Door Occupancy Sign (b) unless required by large_meeting attribute

## Retrieved Lessons
- From "multi-select-mr10-r03": Shared whiteboard (f) is required for breakout groups, and main lighting (a) is consistently rewarded in training/presentation scenarios
- From "multi-select-mr10-r19": Avoid enabling unnecessary devices like door occupancy sign (b) when large_meeting is false
- From "multi-select-mr10-r04": Projector (c) is not required for presentations when remote_attendees is false

## Execution Checklist
1. Enable device `a` (Main lighting) using `enable_device("a")`
2. Enable device `f` (Shared whiteboard link) using `enable_device("f")`
3. Confirm no other devices are needed based on attribute evaluation:
   - `presentation = true` does not require projector (c)
   - `remote_attendees = false` excludes video conferencing (d)
   - `training = false` excludes lectern amplification (e)
4. Call `ready()` to confirm configuration

## Cautions
- Do not assume device requirements based on names (e.g., projector for presentation)
- Only enable devices explicitly supported by historical evidence
- Verify attribute values before enabling any device
- Avoid enabling devices for attributes not explicitly stated in the request

Current observations and environment feedback always override this skill.