# Setup Meeting Room for Training Session with Large Group

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a training session with a large group and no breakout groups, ensuring the room is properly configured.

## Possible Strategies
1. **Enable Main Lighting (a)**: Required for large meetings to ensure visibility.
2. **Enable Lectern Amplification (e)**: Required for training sessions to support audio needs.
3. **Verify No Unnecessary Devices**: Ensure no additional devices like the projector (c) or shared whiteboard link (f) are enabled, as they are not required for this setup.

## Retrieved Lessons
- **Main Lighting (a)** is always required for large meetings (`large_meeting = true`).
- **Lectern Amplification (e)** is required for training sessions (`training = true`).
- **Door Occupancy Sign (b)** is not required in this scenario as remote attendees are absent and breakout groups are not planned.
- **Projector (c)** and **Shared Whiteboard Link (f)** are excluded due to the absence of presentation and breakout groups.

## Execution Checklist
- **Enable Device 'a' (Main Lighting)**: Confirm visibility for large groups.
- **Enable Device 'e' (Lectern Amplification)**: Ensure audio support for training.
- **Call ready()**: Verify the on-list contains exactly 'a' and 'e'.

## Cautions
- Avoid enabling devices not explicitly required by the attributes (e.g., projector or shared whiteboard link).
- Ensure no extra devices are included, as they may cause failure.
- The policy may vary, so rely on the provided reference material and attribute analysis.

Current observations and environment feedback always override this skill.