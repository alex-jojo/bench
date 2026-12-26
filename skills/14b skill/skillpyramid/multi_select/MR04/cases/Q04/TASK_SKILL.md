# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups, presentations, and remote attendees.

## Possible Strategies
1. Identify required devices using historical records and attribute-based rules
2. Enable devices sequentially based on confirmed requirements
3. Confirm readiness with final validation

## Retrieved Lessons
- Video Conferencing Terminal (d) is required when remote_attendees is true (multi-select-mr04-r17)
- Shared Whiteboard Link (f) is required when breakout_groups is true (multi-select-mr04-r17)
- Device requirements should not be assumed based on names alone (multi-select-mr04-r20)

## Execution Checklist
1. Enable Video Conferencing Terminal (d) for remote_attendees=true
2. Enable Shared Whiteboard Link (f) for breakout_groups=true
3. Verify no other attributes require additional devices
4. Confirm readiness with ready() call

## Cautions
- Do not assume projector (c) is required for presentation=true without explicit confirmation
- Main lighting (a) may be context-dependent and not universally required
- Always verify device requirements against historical records rather than attribute names

Current observations and environment feedback always override this skill.