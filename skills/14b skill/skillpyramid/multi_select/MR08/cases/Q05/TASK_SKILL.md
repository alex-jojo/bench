# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with remote attendees, based on venue policy and historical data.

## Possible Strategies
1. Enable devices based on remote_attendees=true and other booking attributes
2. Follow venue policy that may differ from intuitive expectations
3. Verify all decisions against reference material and fact definitions

## Retrieved Lessons
- From multi-select-mr08-r15: Main lighting (a) is always required when the room is occupied, and video conferencing terminal (d) is required when remote_attendees is true.
- From multi-select-mr08-r05: Video conferencing terminal (d) is explicitly required for remote_attendees=true, and main lighting (a) may be required for training sessions even when not explicitly stated.

## Execution Checklist
1. Enable `a` (Main lighting) as baseline requirement for occupied room
2. Enable `d` (Video conferencing terminal) for remote_attendees=true
3. Do not enable `c` (Projector) or `e` (Lectern amplification) as presentation=false and training=false
4. Do not enable `b` (Door occupancy sign) unless explicitly required by venue policy (uncertain, but not confirmed in this context)
5. Confirm readiness with `ready()` after enabling required devices

## Cautions
- Do not assume device requirements based on names alone (e.g., "video conferencing terminal" does not automatically mean it's required)
- Door occupancy sign (b) may be required for all sessions but lacks definitive confirmation
- Single episode evidence may not establish universal rules; follow venue policy strictly

Current observations and environment feedback always override this skill.