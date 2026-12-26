# Meeting Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and remote attendees, following venue-specific policies.

## Possible Strategies
1. Evaluate device requirements based on breakout_groups and remote_attendees attributes using historical patterns
2. Enable required devices sequentially while avoiding unnecessary ones
3. Confirm room readiness with ready() after all required devices are enabled

## Retrieved Lessons
- From multi-select-mr08-r12: Video conferencing terminal (d) is required for remote attendees, and main lighting (a) is always needed
- From multi-select-mr08-r06: Shared whiteboard link (f) is required for breakout groups
- From multi-select-mr08-r18: Main lighting (a) is a baseline requirement for any session

## Execution Checklist
1. **Enable main lighting (a)** - Required for all sessions
2. **Enable video conferencing terminal (d)** - Required when remote_attendees is true
3. **Enable shared whiteboard link (f)** - Required when breakout_groups is true
4. **Confirm readiness** - Use ready() after enabling required devices

## Cautions
- Do not assume device requirements based solely on name matching attributes
- Avoid enabling devices like projector (c) or lectern amplification (e) unless presentation or training attributes are explicitly true
- Each device must be evaluated independently against up to two attributes
- The door occupancy sign (b) is only required for large meetings (large_meeting = true), which is not the case here

Current observations and environment feedback always override this skill.