# Training Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions (training = true) based on meeting attributes and historical policies, ensuring only required devices are enabled.

## Possible Strategies
1. Enable main lighting as a foundational requirement
2. Evaluate additional devices based on training-specific requirements and attribute checks
3. Confirm room readiness with minimal device set

## Retrieved Lessons
- **enable-main-lighting-on-room-ready**: Main lighting (a) is foundational for room readiness and must be enabled first
- **meeting-attribute-based-device-configuration**: Device selection depends on meeting attributes, with training sessions requiring specific devices based on context
- **multi-select-mr07-r03**: Training sessions (training = true) require lectern amplification (e), and presentations (presentation = true) require projector (c) and shared whiteboard (f)

## Execution Checklist
1. Enable device "a" (Main lighting) using enable_device("a")
2. Evaluate if additional devices are required based on attributes:
   - If training = true, enable device "e" (Lectern amplification)
   - If presentation = true, enable devices "c" (Projector) and "f" (Shared whiteboard link)
   - If remote_attendees = true, enable device "d" (Video conferencing terminal)
   - If large_meeting = true, enable device "b" (Door occupancy sign)
   - If breakout_groups = true, enable device "f" (Shared whiteboard link)
3. Confirm the on-list contains exactly the required devices before calling ready()

## Cautions
- Do not assume device requirements based on names alone; strictly follow attribute-based policy evaluation
- Avoid enabling devices not explicitly required by the current attributes (e.g., decorative lights "y" or background music "x")
- Task failure occurs if extra devices are present in the final on-list

Current observations and environment feedback always override this skill.