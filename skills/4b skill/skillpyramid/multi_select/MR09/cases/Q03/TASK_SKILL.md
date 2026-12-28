# Setup Meeting Room for Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation with breakout groups by enabling required devices based on the booking attributes.

## Possible Strategies
1. Identify devices required for presentation and breakout groups.
2. Enable devices sequentially based on the booking attributes.
3. Confirm the room is ready with exactly the needed devices.

## Retrieved Lessons
- **Breakout groups** require a **shared whiteboard link (f)** for collaboration.
- **Presentation** requires **lectern amplification (e)** for audio support.
- **Main lighting (a)** is always required for any event.

## Execution Checklist
1. Enable **Main lighting (a)** for general illumination.
2. Enable **Shared whiteboard link (f)** for breakout group collaboration.
3. Enable **Lectern amplification (e)** for presentation audio support.
4. Call `ready()` to confirm the room is set up correctly.

## Cautions
- Avoid enabling unnecessary devices like video conferencing terminal (d) if remote attendees are not present.
- Ensure no extra devices are enabled beyond the required ones.
- Confirm that all required devices are enabled before calling `ready()`.