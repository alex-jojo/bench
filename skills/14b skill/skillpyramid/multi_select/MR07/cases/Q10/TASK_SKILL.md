# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure essential devices for training sessions with breakout groups, large meetings, and remote attendees based on meeting attributes and historical records.

## Possible Strategies
1. Enable main lighting for large meetings
2. Activate video conferencing for remote attendees
3. Configure shared whiteboard for breakout groups
4. Verify training-specific audio equipment
5. Confirm room readiness with final check

## Retrieved Lessons
- **enable-main-lighting-on-room-ready**: Main lighting is foundational for room readiness and must be enabled first
- **meeting-attribute-based-device-configuration**: Use meeting attributes to determine device activation (remote_attendees → d, breakout_groups → f, training → e, large_meeting → b)
- **multi-select-mr07-r11**: Training sessions with breakout groups require lectern amplification (e) and shared whiteboard link (f)

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Enable device "b" (Door occupancy sign) using enable_device("b") for large_meeting = true
3. Enable device "d" (Video conferencing terminal) using enable_device("d") for remote_attendees = true
4. Enable device "e" (Lectern amplification) using enable_device("e") for training = true
5. Enable device "f" (Shared whiteboard link) using enable_device("f") for breakout_groups = true
6. Confirm the on-list contains exactly ["a", "b", "d", "e", "f"] before calling ready()

## Cautions
- Do not assume device requirements based solely on name matching attributes
- Strictly follow reference material and historical records
- Avoid enabling extra devices (c, x, y) that are not required by current attributes
- Task failure occurs if devices are missing or added incorrectly

Current observations and environment feedback always override this skill.