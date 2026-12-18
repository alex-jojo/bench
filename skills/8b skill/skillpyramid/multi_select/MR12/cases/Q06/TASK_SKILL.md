# Device Requirements for Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable necessary devices for meetings with remote attendees and breakout groups, ensuring connectivity and collaboration tools are activated.

## Possible Strategies
1. Enable video conferencing terminal (d) for remote access.
2. Activate shared whiteboard link (f) for breakout group collaboration.
3. Ensure main lighting (a) is on for visibility.
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Video conferencing terminal (d):** Required for remote attendees (reused from `device-requirements-large-meeting-remote-breakout`).  
- **Shared whiteboard link (f):** Mandatory for breakout groups (reused from `device-requirements-for-training-with-remote-attendees-and-large-groups`).  
- **Main lighting (a):** Always required for visibility (reused from `device-enablement-for-training-with-remote-attendees`).  
- **Door occupancy sign (b):** Not enabled here since `large_meeting` is false, avoiding unnecessary devices.

## Execution Checklist
- **Enable "Video conferencing terminal" (d)** for remote attendees.  
- **Enable "Shared whiteboard link" (f)** for breakout groups.  
- **Enable "Main lighting" (a)** to ensure visibility.  
- Call `ready()` to confirm device setup.  

## Cautions
- Avoid enabling devices not tied to `remote_attendees` or `breakout_groups` (e.g., projector (c) or door occupancy sign (b)).  
- Verify `on` list contains exactly `["d", "f", "a"]` after calling `ready()`.  
- Do not assume `large_meeting` requires additional devices when it is explicitly false.  

Current observations and environment feedback always override this skill.