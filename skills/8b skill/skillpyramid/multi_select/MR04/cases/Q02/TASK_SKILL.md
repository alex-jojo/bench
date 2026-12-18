# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes while adhering to the fixed setup policy and avoiding unnecessary equipment.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement
2. Activate projector (c) and lectern amplification (e) for presentation needs
3. Exclude non-essential devices like video conferencing terminal (d) and shared whiteboard link (f) when not required
4. Verify final configuration with ready() confirmation

## Retrieved Lessons
- Main lighting (a) is always required through the main-lighting-enabling skill
- Projector (c) and lectern amplification (e) are needed for presentations (presentation = true)
- Video conferencing terminal (d) and shared whiteboard link (f) are excluded when remote_attendees = false and breakout_groups = false
- Door occupancy sign (b) and decorative lights (y) are not required for small meetings (large_meeting = false)

## Execution Checklist
1. Enable device `a` (Main lighting) - Required for all meetings
2. Enable device `c` (Projector) - Required for presentations
3. Enable device `e` (Lectern amplification) - Required for presentations
4. Call ready() to confirm configuration

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees = false
- Avoid activating shared whiteboard link (f) without breakout_groups = true
- Ensure main lighting (a) is enabled first as a baseline
- Never include decorative lights (y) or background music (x) for standard meetings
- Verify all devices match the current attribute configuration before final confirmation

Current observations and environment feedback always override this skill.