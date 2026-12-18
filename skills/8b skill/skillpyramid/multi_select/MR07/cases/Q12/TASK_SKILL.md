# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with breakout groups, large meetings, and presentations by mapping attributes to required equipment.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement
2. Activate door occupancy sign (b) for large meetings
3. Use projector (c) for presentations
4. Enable lectern amplification (e) for training sessions
5. Activate shared whiteboard link (f) for breakout groups

## Retrieved Lessons
- Training sessions require audio/visual support (devices c and e) even without explicit presentation
- Breakout groups necessitate shared whiteboard link (f)
- Large meetings require door occupancy sign (b)
- Presentations need projector (c)
- Main lighting (a) is required for all bookings

## Execution Checklist
- enable_device("a") - Main lighting (baseline requirement)
- enable_device("b") - Door occupancy sign (large_meeting = true)
- enable_device("c") - Projector (presentation = true)
- enable_device("e") - Lectern amplification (training = true)
- enable_device("f") - Shared whiteboard link (breakout_groups = true)
- ready() - Confirm room readiness

## Cautions
- Avoid enabling video conferencing terminal (d) as remote_attendees = false
- Do not include background music (x) or decorative lights (y) without explicit attribute correlation
- Verify device necessity through policy mappings rather than direct attribute correlation
- Account for maximum two attribute dependencies per device

Current observations and environment feedback always override this skill.