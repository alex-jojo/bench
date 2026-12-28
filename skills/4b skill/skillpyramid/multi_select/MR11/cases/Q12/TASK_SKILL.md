# Training Room Setup for Large Meeting with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Set up a room for a training session with a large group and breakout groups, requiring devices for presentation, training, and collaborative sessions.

## Possible Strategies
1. Enable main lighting and door occupancy sign for large meeting.
2. Activate projector and lectern amplification for training and presentation.
3. Use shared whiteboard link for collaborative sessions during breakout.
4. Include video conferencing terminal for breakout group coordination.

## Retrieved Lessons
- **training-large-meeting-fixed-devices**: Base devices for large training sessions (main lighting, door sign, projector, lectern).
- **multi-select-mr11-r12**: Additional devices for breakout sessions (shared whiteboard, video conferencing).

## Execution Checklist
1. Enable `a` (Main lighting) - Large meeting requirement.
2. Enable `b` (Door occupancy sign) - Large meeting requirement.
3. Enable `c` (Projector) - Presentation and training.
4. Enable `e` (Lectern amplification) - Training.
5. Enable `f` (Shared whiteboard link) - Breakout collaboration.
6. Enable `d` (Video conferencing terminal) - Breakout group coordination.
7. Call `ready()` after all devices are enabled.

## Cautions
- Only enable devices required by at most two attributes.
- Do not assume remote attendees need video conferencing if `remote_attendees` is false.
- Verify device requirements align with the venue's fixed policy.
Current observations and environment feedback always override this skill.