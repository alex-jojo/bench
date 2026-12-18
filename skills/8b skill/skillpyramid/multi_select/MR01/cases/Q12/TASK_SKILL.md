# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes (presentation, training, breakout groups, large meeting) following the venue's fixed setup policy.

## Possible Strategies
1. Enable **main lighting (a)** for training and presentations
2. Activate **door occupancy sign (b)** for large meetings
3. Power on **projector (c)** for presentations
4. Enable **lectern amplification (e)** for training sessions
5. Confirm readiness with `ready()` after enabling all required devices

## Retrieved Lessons
- **Training sessions** (training = true) require **lectern amplification (e)** and **main lighting (a)** for audio/visual support
- **Presentations** (presentation = true) necessitate **projector (c)** and **main lighting (a)** for visibility
- **Large meetings** (large_meeting = true) require **door occupancy sign (b)** to manage room access
- **Breakout groups** (breakout_groups = true) do not require **shared whiteboard link (f)** in this configuration based on successful trajectories

## Execution Checklist
1. Enable device `a` (Main lighting) for training and presentation needs
2. Enable device `b` (Door occupancy sign) to indicate room occupancy for large meetings
3. Enable device `c` (Projector) for presentation requirements
4. Enable device `e` (Lectern amplification) for audio support during training
5. Call `ready()` to confirm the room is configured correctly

## Cautions
- Avoid enabling **shared whiteboard link (f)** unless breakout group collaboration methods explicitly require it
- Do not assume **video conferencing terminal (d)** is needed since `remote_attendees` is false
- Ensure all devices are enabled before calling `ready()` to avoid configuration errors
- The policy prioritizes attributes over device names, so strictly follow the evaluation criteria

Current observations and environment feedback always override this skill.