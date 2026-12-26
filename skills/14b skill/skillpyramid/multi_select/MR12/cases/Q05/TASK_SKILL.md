# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for remote meetings based on booking attributes

## Possible Strategies
1. Always enable main lighting (a) as it is required for all bookings
2. Enable video conferencing terminal (d) when remote_attendees is true
3. Verify no other attributes (presentation, training, large_meeting, breakout_groups) require additional devices
4. Confirm room readiness with exactly the required devices enabled

## Retrieved Lessons
- From "device-requirement-attributes": Main lighting is always required, and other devices depend on specific attributes
- From "multi-select-mr12-r20": Video conferencing terminal (d) is required when remote_attendees is true
- From "multi-select-mr12-r13": Extra devices like projector (c) or shared whiteboard (f) can cause failure if not required by attributes

## Execution Checklist
1. Enable main lighting (a) - always required
2. Enable video conferencing terminal (d) - required when remote_attendees is true
3. Verify no other attributes (presentation, training, large_meeting, breakout_groups) are true that would require additional devices
4. Confirm the on-list contains exactly [a, d] before calling ready()

## Cautions
- Do not assume device requirements based on names alone; follow the fixed setup policy strictly
- Ensure no extra devices are enabled beyond what the policy requires
- A failed ready() call may indicate missing or extra devices, but the final on-list must match exactly

Current observations and environment feedback always override this skill.