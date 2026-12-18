# Device Configuration for Training with Remote Attendees, Breakout Groups, and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session with remote attendees, breakout groups, and large meeting requirements by enabling the correct devices based on the provided attributes.

## Possible Strategies
1. Enable foundational devices for large meetings (main lighting and door occupancy sign)
2. Activate video conferencing terminal for remote attendees
3. Enable shared whiteboard link for breakout groups
4. Verify no unnecessary devices are included

## Retrieved Lessons
- **Device Configuration for Training with Remote and Breakout Groups**: Requires video conferencing terminal (d) for remote attendees, shared whiteboard link (f) for breakout groups, and foundational devices (a, b) for large meetings.
- **Device Requirements for Training Sessions with Presentations and Remote Attendees**: Confirms that video conferencing terminal (d) is required for remote attendees and shared whiteboard link (f) is required for breakout groups.
- **Provisional Device Setup for Training with Remote Attendees and Breakout Groups**: Validates that main lighting (a) and door occupancy sign (b) are enabled for large meetings, video conferencing terminal (d) for remote attendees, and shared whiteboard link (f) for breakout groups.

## Execution Checklist
1. **Enable Main Lighting (a)** - Required for large meetings (large_meeting = true)
2. **Enable Door Occupancy Sign (b)** - Required for large meetings (large_meeting = true)
3. **Enable Video Conferencing Terminal (d)** - Required for remote attendees (remote_attendees = true)
4. **Enable Shared Whiteboard Link (f)** - Required for breakout groups (breakout_groups = true)
5. **Confirm** - Call `ready()` after enabling all required devices

## Cautions
- Do not enable unnecessary devices like projector (c) or lectern amplification (e) as they were not rewarded in historical records
- Ensure no devices are left off that are required based on the attributes
- Verify the final on-list contains exactly the required devices before calling `ready()`

Current observations and environment feedback always override this skill.