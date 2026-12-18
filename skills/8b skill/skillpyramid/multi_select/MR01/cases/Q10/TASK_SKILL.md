# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup based on attributes like training, remote attendance, breakout groups, and meeting size.

## Possible Strategies
1. Enable main lighting (a) for basic illumination
2. Activate door occupancy sign (b) for training sessions and large meetings
3. Use video conferencing terminal (d) for remote attendees
4. Enable lectern amplification (e) for training sessions
5. Activate shared whiteboard link (f) for breakout groups

## Retrieved Lessons
- Training sessions require lectern amplification (e) and door occupancy sign (b)
- Remote attendees necessitate video conferencing terminal (d)
- Large meetings require door occupancy sign (b)
- Breakout groups may require shared whiteboard link (f)
- Main lighting (a) is always required

## Execution Checklist
1. Enable device 'a' (Main lighting) - Always required
2. Enable device 'b' (Door occupancy sign) - Required for training and large meetings
3. Enable device 'd' (Video conferencing terminal) - Required for remote attendees
4. Enable device 'e' (Lectern amplification) - Required for training
5. Enable device 'f' (Shared whiteboard link) - Required for breakout groups
6. Call ready() to confirm setup

## Cautions
- Avoid assuming device requirements based solely on name
- Verify each device's necessity against policy rules
- Follow exact attribute combinations from historical records
- The absence of a device in a successful trajectory does not confirm it is never required

Current observations and environment feedback always override this skill.