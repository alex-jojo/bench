# Meeting Device Configuration Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices conditionally based on meeting attributes (presentation, remote_attendees, breakout_groups) while reusing foundational lighting activation.

## Possible Strategies
1. Enable main lighting (a) as a foundational requirement
2. Enable presentation-related devices (c, e) if presentation is true
3. Enable remote communication infrastructure (d) if remote_attendees is true
4. Enable collaboration tools (f) for breakout groups
5. Confirm room readiness with final verification

## Retrieved Lessons
- **meeting-attribute-based-device-configuration**: Suggests main lighting activation as a base, and conditional device activation based on meeting attributes
- **enable-main-lighting-on-room-ready**: Confirms main lighting as foundational requirement
- **multi-select-mr07-r03**: Indicates projector (c) and shared whiteboard (f) are required for presentations

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Enable device "c" (Projector) using enable_device("c") if presentation is true
3. Enable device "d" (Video conferencing terminal) using enable_device("d") if remote_attendees is true
4. Enable device "e" (Lectern amplification) using enable_device("e") if presentation is true
5. Enable device "f" (Shared whiteboard link) using enable_device("f") if breakout_groups is true
6. Confirm the on-list contains exactly "a", "c", "d", "e", "f" before calling ready()

## Cautions
- Avoid assuming device requirements based solely on name matching; strictly follow the fixed setup policy
- Do not enable devices not explicitly required by the meeting attributes (e.g., "b", "x", "y")
- Task failure occurs if extra devices are enabled or required devices are missing

Current observations and environment feedback always override this skill.