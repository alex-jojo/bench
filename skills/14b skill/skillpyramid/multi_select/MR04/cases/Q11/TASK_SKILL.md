# Meeting Room Device Setup for Training with Breakouts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with remote attendees, breakout groups, and presentations in a large meeting setting.

## Possible Strategies
1. Enable video conferencing for remote access
2. Activate breakout support with shared whiteboard
3. Ensure audio support for training
4. Maintain baseline lighting
5. Verify large meeting requirements

## Retrieved Lessons
- Training with remote attendees requires video conferencing terminal (d), lectern amplification (e), and shared whiteboard (f) for breakout groups [multi-select-mr04-r17]
- Large meetings require main lighting (a) and door occupancy sign (b) [multi-select-mr04-r20]
- Training sessions need lectern amplification (e) and shared whiteboard (f) for collaboration [multi-select-mr04-r08]
- Main lighting (a) is always required for room readiness [multi-select-mr04-r09]

## Execution Checklist
1. Enable **Main lighting (a)** - Always required for room readiness
2. Enable **Video conferencing terminal (d)** - Required for remote_attendees=true
3. Enable **Lectern amplification (e)** - Required for training=true
4. Enable **Shared whiteboard link (f)** - Required for breakout_groups=true
5. Enable **Door occupancy sign (b)** - Required for large_meeting=true (contested but supported by r20)
6. Confirm no other devices are needed (projector c, background music x, decorative lights y are not required here)

## Cautions
- Do not assume device requirements based solely on device names (e.g., presentation ≠ projector)
- Verify each device against at most two attributes
- Ensure exact device count matches policy requirements
- Door occupancy sign (b) requirement for large meetings is contested - confirm with additional testing if needed

Current observations and environment feedback always override this skill.