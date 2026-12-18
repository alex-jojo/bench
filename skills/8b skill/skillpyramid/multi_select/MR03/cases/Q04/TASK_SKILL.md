# Meeting Room Setup Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device requirements for meetings with breakout groups, presentation, and remote attendees, then enable devices and confirm room readiness.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote attendees
2. Activate projector (c) for presentation
3. Enable shared whiteboard link (f) for breakout groups
4. Activate door occupancy sign (b) for room status visibility
5. Confirm room readiness with final device enablement

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for remote attendees (confirmed by reward in R12)
- **Projector (c)** is required for presentations (confirmed by reward in R12)
- **Shared whiteboard link (f)** is required for breakout groups (confirmed by reward in R12)
- **Door occupancy sign (b)** is required for room status visibility (confirmed by reward in R12)
- **Main lighting (a)**, **lectern amplification (e)**, and **background music (x)** are not required (no reward in R12)

## Execution Checklist
1. Enable device `d` (Video conferencing terminal) - Required for remote attendees
2. Enable device `c` (Projector) - Required for presentation
3. Enable device `f` (Shared whiteboard link) - Required for breakout groups
4. Enable device `b` (Door occupancy sign) - Required for room status visibility
5. Call `ready()` to confirm room readiness

## Cautions
- Do not enable devices not explicitly required by the attributes
- Verify each device's necessity against the policy guidelines
- The fixed setup policy may require additional devices not directly tied to attributes
- Avoid enabling devices that did not contribute to task success in historical records

Current observations and environment feedback always override this skill.