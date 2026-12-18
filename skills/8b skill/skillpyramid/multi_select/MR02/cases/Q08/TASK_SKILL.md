# Meeting Room Setup for Large In-Person Meetings

This skill provides a reusable framework for configuring room devices based on meeting attributes. The agent must adapt the strategy to current observations and environment feedback.

## Purpose
Configure essential devices for large in-person meetings without remote attendees, presentations, or breakout groups by enabling main lighting, door occupancy signs, and lectern amplification.

## Possible Strategies
1. Enable main lighting using the main-lighting-required skill for visibility
2. Activate door occupancy sign (b) to indicate room status for large groups
3. Enable lectern amplification (e) for audio support in large gatherings
4. Confirm room readiness with final check

## Retrieved Lessons
- **main-lighting-required**: Main lighting (a) is always required for large meetings, training, or remote sessions
- **multi-select-mr02-r18**: Door occupancy sign (b) and lectern amplification (e) are essential for large in-person meetings without remote attendees

## Execution Checklist
- Enable device `a` (Main lighting) via main-lighting-required skill
- Enable device `b` (Door occupancy sign) for large group management
- Enable device `e` (Lectern amplification) for audio support
- Confirm final setup with `ready()` call

## Cautions
- This configuration assumes no remote attendees, presentations, or breakout groups
- Verify no additional devices are enabled beyond a, b, and e
- Adjust setup if meeting attributes change (e.g., add video conferencing for remote attendees)

Current observations and environment feedback always override this skill.