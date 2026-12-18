# Device Enablement for Remote Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices for meetings with remote attendees using attribute-driven device requirements to ensure proper room setup.

## Possible Strategies
1. **Identify required devices** based on `remote_attendees=true` and other attributes
2. **Enable devices sequentially** using `enable_device()` for each required device
3. **Confirm room readiness** with `ready()` after all required devices are enabled

## Retrieved Lessons
- **Main lighting (a)** is required for all bookings (confirmed by historical records)
- **Video conferencing terminal (d)** is required when `remote_attendees=true` (confirmed by reward for enabling d in R05)
- **Lectern amplification (e)** is required for training sessions, but not needed here
- **Door occupancy sign (b)** is required for large meetings, which is not applicable here
- **Projector (c)** and **Shared whiteboard link (f)** are excluded due to no presentation or breakout groups
- **Background music (x)** and **Decorative lights (y)** have no evidence of necessity

## Execution Checklist
1. **Enable Main lighting (a)** - Required for all bookings
2. **Enable Video conferencing terminal (d)** - Required for remote attendees
3. **Call ready()** - Confirm the room is ready with the complete set of enabled devices

## Cautions
- **Avoid enabling unnecessary devices** like projector (c) or shared whiteboard link (f) when not required
- **Verify against the fixed setup policy** rather than everyday expectations
- **Ensure no extra devices** are enabled beyond those strictly required for the current attributes
- **Do not assume** device requirements based solely on attribute names

Current observations and environment feedback always override this skill.