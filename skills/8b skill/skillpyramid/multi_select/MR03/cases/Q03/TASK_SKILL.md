# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify required devices for meetings with breakout groups and presentations by leveraging attribute-based device rules.

## Possible Strategies
1. Evaluate presentation and breakout_groups attributes
2. Enable projector (c) for presentation
3. Enable shared whiteboard link (f) for breakout groups
4. Enable lectern amplification (e) for presentation
5. Confirm room readiness with final check

## Retrieved Lessons
- When breakout_groups = true and presentation = true, enable shared whiteboard link (f) and projector (c)
- Lectern amplification (e) is required for presentations
- Video conferencing terminal (d) is not needed when remote_attendees = false
- Main lighting (a) and door occupancy sign (b) are not required for small meetings without training

## Execution Checklist
- Enable projector (c) for presentation
- Enable shared whiteboard link (f) for breakout groups
- Enable lectern amplification (e) for presentation
- Call ready() to confirm room readiness

## Cautions
- Avoid enabling devices not tied to explicit attributes
- Verify that no unnecessary devices are included
- Confirm room readiness only after all required devices are enabled

Current observations and environment feedback always override this skill.