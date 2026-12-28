# Setup Meeting Room for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup based on attributes for a training session with breakout groups, large meeting, presentation, and remote attendees.

## Possible Strategies
1. Identify devices required for each attribute: large meeting, remote attendees, training, presentation, and breakout groups.
2. Prioritize devices based on the fixed setup policy and historical records.
3. Enable devices one by one and confirm readiness.

## Retrieved Lessons
- **Large meeting (true)** requires Main lighting (a) and Door occupancy sign (b).
- **Remote attendees (true)** requires Video conferencing terminal (d).
- **Training (true)** requires Projector (c) and Lectern amplification (e) for presentation.
- **Breakout groups (true)** may require Shared whiteboard link (f), but historical records indicate it's not always required.

## Execution Checklist
1. **Enable Main lighting (a)** for large meeting.
2. **Enable Door occupancy sign (b)** for large meeting.
3. **Enable Video conferencing terminal (d)** for remote attendees.
4. **Enable Projector (c)** and **Lectern amplification (e)** for training and presentation.
5. **Call ready()** after enabling all required devices.

## Cautions
- Avoid assuming device requirements beyond two attributes.
- Confirm device necessity through policy and historical records.
- Ensure all attributes are addressed and no unnecessary devices are enabled.

Current observations and environment feedback always override this skill.