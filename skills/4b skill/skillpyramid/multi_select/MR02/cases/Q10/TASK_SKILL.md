# Meeting Room Setup for Training with Remote Attendees, Large Meeting, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To enable the required devices for a training session with remote attendees, large meeting, and breakout groups, ensuring the room is fully prepared according to the venue's fixed setup policy and attribute-based requirements.

## Possible Strategies
1. **Identify devices required by each attribute**:
   - **Training (true)** → Projector (c) for presentations.
   - **Remote attendees (true)** → Video conferencing terminal (d) for remote participation.
   - **Large meeting (true)** → Door occupancy sign (b) to indicate room availability.
   - **Breakout groups (true)** → Shared whiteboard link (f) for collaborative work.
   - **Main lighting (a)** is always on per the fixed setup policy.

2. **Verify that no unnecessary devices are enabled**:
   - Avoid enabling devices like Lectern amplification (e) or Background music (x) unless explicitly required by attributes.

3. **Confirm the final setup with `ready()`**:
   - Ensure the on-list contains exactly the required devices after enabling them.

## Retrieved Lessons
- **Training and remote attendees** require Projector (c) and Video conferencing terminal (d) respectively.
- **Large meeting** necessitates Door occupancy sign (b) for room availability.
- **Breakout groups** require Shared whiteboard link (f) for collaboration.
- **Main lighting (a)** is always on, regardless of attributes.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required per the fixed setup policy.
2. **Enable Door occupancy sign (b)**: Required for large meetings.
3. **Enable Projector (c)**: Required for training sessions.
4. **Enable Video conferencing terminal (d)**: Required for remote attendees.
5. **Enable Shared whiteboard link (f)**: Required for breakout groups.
6. **Call `ready()`**: Confirm the on-list contains exactly the required devices.

## Cautions
- **Do not assume device requirements based on attribute names**. Verify each device's necessity against the policy and fact definitions.
- **Avoid enabling unnecessary devices** like Lectern amplification (e) or Background music (x) unless explicitly required.
- **Ensure the final on-list matches exactly** the required devices to avoid failure.

Current observations and environment feedback always override this skill.