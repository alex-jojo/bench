# Large Meeting Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meeting Room Setup for large meetings with no remote attendees, no training, and no breakout groups

## Possible Strategies
Evaluate each device against the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using the fixed setup policy and historical records. Enable required devices one at a time based on attribute evaluation.

## Retrieved Lessons
- enable-video-conferencing-when-remote: Shows pattern for conditional device activation based on remote_attendees
- multi-select-mr09-r04: Demonstrates handling of large meetings with related attributes

## Execution Checklist
1. Check if `large_meeting` is true (confirmed in initial observation)
2. Enable device `a` (Main lighting) as it is required for large meetings
3. Enable device `b` (Door occupancy sign) as it is required for large meetings
4. Do not enable video conferencing terminal (d) since `remote_attendees` is false
5. Do not enable projector (c), shared whiteboard (f), or other devices as they are not required for this configuration
6. Confirm room readiness with ready() call after enabling required devices

## Cautions
Do not assume device requirements based on names alone; strictly follow attribute-based policy evaluation. Verify that no extraneous devices are enabled as they will cause failure. Always confirm the final on-list contains exactly the required devices.