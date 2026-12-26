# Meeting Room Device Configuration for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with large groups, breakout groups, and remote attendees by enabling main lighting, door occupancy signs, and video conferencing terminals.

## Possible Strategies
1. Enable main lighting (a) for all training sessions
2. Enable door occupancy sign (b) for large meetings
3. Enable video conferencing terminal (d) for remote attendees
4. Verify final configuration with ready() after enabling required devices

## Retrieved Lessons
- "enable-video-conferencing-when-remote" (remote attendees → device d)
- "multi-select-mr09-r15" (training + large meeting + breakout groups → devices a, b, d)

## Execution Checklist
1. Enable device `a` (Main lighting) for training sessions
2. Enable device `b` (Door occupancy sign) for large meetings
3. Enable device `d` (Video conferencing terminal) when remote_attendees is true
4. Confirm on-list contains exactly [a, b, d] before calling ready()

## Cautions
- Do not assume device requirements based solely on attribute names
- Avoid enabling devices not explicitly indicated by attribute combinations
- Always verify final on-list completeness before submission

Current observations and environment feedback always override this skill.