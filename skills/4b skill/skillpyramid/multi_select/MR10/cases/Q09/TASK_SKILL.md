# Setup for Training with Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Training with Large Group

## Possible Strategies
1. Identify devices required based on training and large_meeting attributes.
2. Enable each required device.
3. Confirm room readiness with ready().

## Retrieved Lessons
- **Main lighting (a)** is required for large meetings (large_meeting = true).
- **Door occupancy sign (b)** is a standard requirement for large events.
- **Video conferencing terminal (d)** is not required since remote_attendees = false and breakout_groups = false.
- **Projector (c)** and **lectern amplification (e)** are not needed as presentation = false.
- **Shared whiteboard link (f)**, **background music (x)**, and **decorative lights (y)** are not required based on the attributes.

## Execution Checklist
1. Check that `training` is true and `large_meeting` is true.
2. Enable **Main lighting (a)** for adequate illumination in a large meeting.
3. Enable **Door occupancy sign (b)** to indicate room status for large groups.
4. Confirm room readiness with `ready()` after enabling the required devices.

## Cautions
- Ensure no unnecessary devices are enabled (e.g., video conferencing terminal for remote attendees is not needed here).
- Verify that devices are only enabled based on the two attributes (training and large_meeting) as per the policy.
- If the on-list contains extra devices, the task will fail. Only enable devices explicitly tied to the attributes.