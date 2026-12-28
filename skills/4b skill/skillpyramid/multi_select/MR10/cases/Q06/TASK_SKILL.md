# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room with devices required for remote attendees and breakout groups, ensuring exactly the necessary equipment is enabled.

## Possible Strategies
1. **Identify required devices** based on the attributes: `remote_attendees` (true) and `breakout_groups` (true).
2. **Enable devices** for remote access (video conferencing terminal) and group collaboration (shared whiteboard link).
3. **Confirm readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for remote attendees (true).
- **Shared whiteboard link (f)** is needed for breakout groups (true).
- **Main lighting (a)** and **door occupancy sign (b)** are always required for any meeting, but their inclusion depends on venue-specific policies not explicitly tied to the attributes.

## Execution Checklist
1. **Enable video conferencing terminal (d)**: Required for remote attendees.
2. **Enable shared whiteboard link (f)**: Needed for breakout groups.
3. **Call `ready()`** to confirm the room is ready. Ensure no unnecessary devices (e.g., projector, amplification) are enabled.

## Cautions
- **Avoid enabling unnecessary devices** (e.g., projector, lectern amplification) unless explicitly required by attributes.
- **Verify the fixed venue policy** for devices like main lighting (a) and door occupancy sign (b), as they may be required regardless of attributes.
- **Check for conflicts** between attributes and device requirements. For example, breakout groups may not always require a whiteboard link, but the policy mandates it here.