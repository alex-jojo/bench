# Meeting Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting based on policy constraints and attribute values.

## Possible Strategies
1. Enable main lighting (a) as always required for large meetings
2. Enable door occupancy sign (b) for large meeting scenarios
3. Enable lectern amplification (e) for large meetings regardless of presentation status
4. Confirm room readiness with final check

## Retrieved Lessons
- Large meetings require main lighting (a), door occupancy sign (b), and lectern amplification (e) based on historical success patterns
- Video conferencing terminal (d) and shared whiteboard link (f) are only required when remote attendees or breakout groups are present
- Background music (x) and decorative lights (y) are not required for standard large meetings

## Execution Checklist
1. Enable "Main lighting" (a) - Required for all large meetings
2. Enable "Door occupancy sign" (b) - Required for large meeting scenarios
3. Enable "Lectern amplification" (e) - Required for large meetings regardless of presentation
4. Call `ready()` to confirm device setup

## Cautions
- Avoid enabling devices not explicitly required by attributes (e.g., video conferencing terminal for non-remote meetings)
- Do not assume presentation requirements - only enable devices based on explicit attribute values
- Verify final on-list contains exactly the required devices before confirming readiness

Current observations and environment feedback always override this skill.