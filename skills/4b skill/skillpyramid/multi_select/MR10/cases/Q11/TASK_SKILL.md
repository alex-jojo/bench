# Device Selection for Training with Remote Attendees, Presentation, Large Meeting, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session with remote attendees, presentation, large meeting, and breakout groups, ensuring compliance with venue policies and attribute requirements.

## Possible Strategies
1. **Map attributes to device requirements**:
   - **Training** requires projector (c) and lectern amplification (e).
   - **Presentation** requires projector (c) and lectern amplification (e).
   - **Remote attendees** require video conferencing terminal (d).
   - **Large meeting** requires main lighting (a).
   - **Breakout groups** require shared whiteboard link (f).
2. **Apply fixed venue policies**:
   - **Main lighting (a)** and **door occupancy sign (b)** are always required by venue policy.
3. **Confirm final on-list via `ready()`**.

## Retrieved Lessons
- **Main lighting (a)** and **door occupancy sign (b)** are always required by venue policy, regardless of attributes.
- **Projector (c)** is required by both **presentation** and **training**.
- **Video conferencing terminal (d)** is required by **remote attendees** and **training**.
- **Lectern amplification (e)** is required by **presentation** and **training**.
- **Shared whiteboard link (f)** is required by **breakout groups** and **training**.

## Execution Checklist
1. **Enable main lighting (a)**: Required by venue policy and large meeting.
2. **Enable door occupancy sign (b)**: Required by venue policy.
3. **Enable projector (c)**: Required by presentation and training.
4. **Enable video conferencing terminal (d)**: Required by remote attendees and training.
5. **Enable lectern amplification (e)**: Required by presentation and training.
6. **Enable shared whiteboard link (f)**: Required by breakout groups and training.
7. **Call `ready()`** to confirm the room is ready.

## Cautions
- **Avoid enabling devices not explicitly tied to two attributes** (e.g., background music x, decorative lights y).
- **Venue policies override intuitive expectations** (e.g., door occupancy sign (b) is always on).
- **Ensure the on-list contains exactly the required devices** after enabling. Extra or missing devices cause failure.