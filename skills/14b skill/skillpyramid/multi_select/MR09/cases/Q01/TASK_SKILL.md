# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using a fixed setup policy

## Possible Strategies
1. Evaluate booking attributes against historical patterns
2. Enable devices based on explicit policy rules derived from past episodes
3. Confirm readiness only when required devices match the policy

## Retrieved Lessons
- Video conferencing terminal (d) is required only when remote_attendees is true (enable-video-conferencing-when-remote)
- Main lighting (a) and door occupancy sign (b) are required when large_meeting is true (multi-select-mr09-r01)
- Projector (c) is required when presentation is true (multi-select-mr09-r03)
- Lectern amplification (e) is required when training is true (multi-select-mr09-r05)
- Shared whiteboard link (f) may be required for breakout groups (multi-select-mr09-r04)

## Execution Checklist
1. Check booking attributes: presentation, remote_attendees, training, large_meeting, breakout_groups
2. Enable devices based on these rules:
   - If remote_attendees is true → enable d
   - If large_meeting is true → enable a and b
   - If presentation is true → enable c
   - If training is true → enable e
   - If breakout_groups is true → consider f
3. Do not enable devices for attributes not explicitly triggered
4. Confirm readiness with ready() only when all required devices are enabled

## Cautions
- Do not assume device requirements based on names alone
- Avoid enabling devices for attributes not explicitly triggered
- A single episode cannot establish universal rules
- Always verify final on-list matches policy requirements
- No devices are required when all attributes are false

Current observations and environment feedback always override this skill.