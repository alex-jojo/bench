# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with breakout groups, large attendance, presentation, remote attendees, and training by mapping attributes to required equipment.

## Possible Strategies
1. Enable main lighting (a) for all bookings
2. Activate door occupancy sign (b) for large meetings
3. Use video conferencing terminal (d) for remote attendees
4. Enable projector (c) for presentations
5. Activate lectern amplification (e) for training
6. Enable shared whiteboard link (f) for breakout groups

## Retrieved Lessons
- Training sessions require audio/visual support (devices c and e) even without explicit presentation
- Remote attendees necessitate video conferencing terminal (d)
- Breakout groups require shared whiteboard link (f)
- Large meetings need door occupancy sign (b)
- Presentations require projector (c)
- Main lighting (a) is always required

## Execution Checklist
1. enable_device("a") - Main lighting (required for all bookings)
2. enable_device("b") - Door occupancy sign (large_meeting = true)
3. enable_device("c") - Projector (presentation = true)
4. enable_device("d") - Video conferencing terminal (remote_attendees = true)
5. enable_device("e") - Lectern amplification (training = true)
6. enable_device("f") - Shared whiteboard link (breakout_groups = true)
7. ready() - Confirm final device configuration

## Cautions
- Avoid enabling devices not explicitly required by attribute mappings
- Verify device order follows historical reward patterns
- Do not assume device requirements based solely on attribute names
- Ensure no extra devices are included in the final on-list

Current observations and environment feedback always override this skill.