# Setup Training with Remote Attendees, Large Group, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for training with remote attendees, large group, and breakout groups. Ensure all required devices are enabled and confirm room readiness.

## Possible Strategies
1. Identify devices based on attributes: training, remote_attendees, large_meeting, and breakout_groups.
2. Enable devices required by at most two attributes.
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Training (true)** requires projector (c) and lectern amplification (e).
- **Remote_attendees (true)** requires video conferencing terminal (d).
- **Large_meeting (true)** requires main lighting (a) and door occupancy sign (b).
- **Breakout_groups (true)** requires shared whiteboard link (f).

## Execution Checklist
1. Enable **a (Main lighting)** – required by large_meeting.
2. Enable **b (Door occupancy sign)** – required by large_meeting and breakout_groups.
3. Enable **c (Projector)** – required by training.
4. Enable **d (Video conferencing terminal)** – required by remote_attendees and breakout_groups.
5. Enable **e (Lectern amplification)** – required by training and large_meeting.
6. Enable **f (Shared whiteboard link)** – required by breakout_groups.
7. Call **ready()** to confirm the room is ready.

## Cautions
- Ensure no extra devices are enabled (e.g., background music x is not required).
- Verify each device is required by at most two attributes.
- If the final on-list contains extra devices, the task fails.
- The policy may differ from expectations; rely only on the provided attributes and historical records.