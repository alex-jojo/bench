# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and enable them sequentially to ensure readiness.

## Possible Strategies
1. Enable main lighting (a) as it's required for all bookings
2. Activate video conferencing terminal (d) for remote attendees
3. Enable whiteboard link (f) for breakout groups
4. Activate lectern amplification (e) for presentation needs
5. Confirm configuration with ready() call

## Retrieved Lessons
- Remote attendees require video conferencing terminal (d) based on trajectory R05 evidence
- Breakout groups necessitate whiteboard link (f) per training-with-breakout-groups mappings
- Presentations require lectern amplification (e) from attribute-to-device correlations
- Main lighting (a) is always required as confirmed in R05 and R11 trajectories

## Execution Checklist
1. Enable device a (Main lighting)
2. Enable device d (Video conferencing terminal)
3. Enable device f (Shared whiteboard link)
4. Enable device e (Lectern amplification)
5. Call ready() to confirm configuration

## Cautions
- Avoid enabling devices not explicitly tied to attributes (e.g., b, c, x, y)
- Verify device order based on reward patterns from historical trajectories
- Do not assume device necessity from attribute names alone

Current observations and environment feedback always override this skill.