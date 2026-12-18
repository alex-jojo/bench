# Setup Training Room Devices

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure essential devices for training sessions based on profile attributes and policy guidelines.

## Possible Strategies
1. Enable main lighting (a) for training sessions
2. Enable door occupancy sign (b) for in-person training sessions
3. Confirm room readiness with ready()

## Retrieved Lessons
- Main lighting (a) is required for all training sessions
- Door occupancy sign (b) is required for in-person training sessions (remote_attendees = false)
- No need for video conferencing terminal (d), projector (c), or shared whiteboard link (f) with current profile attributes

## Execution Checklist
1. Enable device "a" (Main lighting) for training sessions
2. Enable device "b" (Door occupancy sign) for in-person training
3. Call ready() to confirm setup

## Cautions
- Avoid enabling unnecessary devices like projector (c) or video conferencing terminal (d) when not required
- Ensure no extra devices are enabled beyond the required set
- Verify final on-list contains exactly "a" and "b" before confirming readiness

Current observations and environment feedback always override this skill.