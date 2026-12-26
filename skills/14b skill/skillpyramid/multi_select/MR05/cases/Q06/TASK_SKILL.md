# Meeting Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices for meetings with breakout groups and remote attendees based on attribute-specific rules and historical patterns.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Evaluate if breakout groups require shared whiteboard link (f) based on historical patterns
3. Avoid enabling unnecessary devices like background music (x) or decorative lights (y)
4. Confirm final device list matches requirements

## Retrieved Lessons
- **multi-select-mr05-r13**: Main lighting (a) and door occupancy sign (b) are needed for group meetings, but only when large_meeting is true
- **multi-select-mr05-r12**: Video conferencing terminal (d) is essential for remote attendees
- **multi-select-mr05-r06**: Lighting/occupancy devices are reused when large_meeting is true

## Execution Checklist
1. Check if `remote_attendees = true` - Enable device `d` (Video conferencing terminal)
2. Check if `breakout_groups = true` - Consider enabling `f` (Shared whiteboard link) if evidence supports it
3. Verify no other attributes (presentation, training, large_meeting) require additional devices
4. Confirm no extra devices are enabled
5. Call `ready()` when on-list contains exactly required devices

## Cautions
- Do not assume device requirements based solely on device names
- Breakout groups may not require shared whiteboard link without additional attributes
- Avoid enabling decorative lights (y) or background music (x) unless explicitly required
- Task failure occurs with missing or extra devices

Current observations and environment feedback always override this skill.