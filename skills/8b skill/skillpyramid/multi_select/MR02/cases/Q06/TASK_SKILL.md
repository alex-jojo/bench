# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for breakout groups and remote attendees using a fixed setup policy.

## Possible Strategies
1. Enable main lighting for visibility when remote attendees are present
2. Activate video conferencing terminal for remote connectivity
3. Enable shared whiteboard link for breakout group collaboration
4. Use door occupancy sign to indicate room status

## Retrieved Lessons
- Main lighting (a) is required for remote meetings (from main-lighting-required)
- Video conferencing terminal (d) is needed for remote attendees (from multi-select-mr02-r14)
- Shared whiteboard link (f) supports breakout groups (from device-requirements-training-breakout)
- Door occupancy sign (b) indicates room status (from multi-select-mr02-r19)

## Execution Checklist
- Enable device `a` (Main lighting) for visibility with remote attendees
- Enable device `b` (Door occupancy sign) to show room status
- Enable device `d` (Video conferencing terminal) for remote connectivity
- Enable device `f` (Shared whiteboard link) for breakout collaboration
- Call `ready()` to confirm configuration

## Cautions
- Avoid enabling devices not required by the specific attributes
- Verify all required devices are enabled before calling ready()
- Do not include devices for training or large meetings when not needed

Current observations and environment feedback always override this skill.