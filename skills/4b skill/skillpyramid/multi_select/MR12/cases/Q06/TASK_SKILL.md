# Device Allocation for Meeting Setup with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for meetings with remote attendees and breakout groups by applying attribute-driven rules to a fixed setup policy.

## Possible Strategies
1. Identify devices required for remote_attendees (video conferencing terminal `d`).  
2. Determine devices needed for breakout_groups (shared whiteboard link `f`).  
3. Confirm all required devices are enabled and no extras are included.  

## Retrieved Lessons
- **Remote attendees (true):** Video conferencing terminal (`d`) is required for remote participation.  
- **Breakout groups (true):** Shared whiteboard link (`f`) is needed for collaborative tools during group work.  
- **Venue policy:** Always starts with all devices off; only enable devices explicitly mandated by attributes.  

## Execution Checklist
1. **Enable video conferencing terminal (`d`)** for remote attendees.  
2. **Enable shared whiteboard link (`f`)** for breakout groups.  
3. Call `ready()` to confirm the on-list contains exactly `d` and `f`.  

## Cautions
- Assume venue policy overrides common expectations; verify device functionality matches meeting needs.  
- Avoid enabling devices not explicitly tied to attributes (e.g., `a`, `b`, `c`, `e`).  
- If `ready()` fails, check for extra devices (e.g., `b`, `f`) or missing required ones (`d`).  

Current observations and environment feedback always override this skill.