# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room with devices required for a presentation and breakout groups, ensuring all necessary equipment is enabled and confirmed.

## Possible Strategies
1. **Identify devices based on attributes**: 
   - **Presentation (true)** → Enable **Projector (c)**.
   - **Breakout groups (true)** → Consider **Shared whiteboard link (f)**, but verify if required.
   - **Standard setup** → Enable **Main lighting (a)** and **Door occupancy sign (b)** as per fixed policy.

2. **Check for fixed venue policy**: 
   - Devices like **Main lighting (a)** and **Door occupancy sign (b)** are always required regardless of attributes.

3. **Avoid unnecessary devices**: 
   - **Video conferencing terminal (d)** is not needed since **remote_attendees** is false.
   - **Lectern amplification (e)** and **Background music (x)** are not required for a small, in-person meeting.

## Retrieved Lessons
- **Projector (c)** is required for presentation (true).
- **Main lighting (a)** and **Door occupancy sign (b)** are standard for all meetings.
- **Shared whiteboard link (f)** is not required for breakout groups if no training session is planned.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for visibility in any meeting.
2. **Enable Door occupancy sign (b)**: Part of fixed setup policy for room availability.
3. **Enable Projector (c)**: Required for presentation.
4. **Confirm setup**: Call `ready()` after enabling all required devices.

## Cautions
- Ensure **no unnecessary devices** are enabled (e.g., video conferencing terminal, background music).
- Verify that **breakout groups** do not require additional devices like whiteboard links unless explicitly stated.
- Always confirm the final on-list matches the required devices before calling `ready()`.