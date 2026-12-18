# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on booking attributes and venue policy, ensuring all required equipment is enabled while avoiding unnecessary devices.

## Possible Strategies
1. Start with foundational devices for all meetings
2. Add specialized equipment based on specific attributes
3. Confirm room readiness with final check

## Retrieved Lessons
- Base devices (a, b) are always required for any meeting
- No remote attendees or presentations means no need for video conferencing (d) or projectors (c)
- Training sessions require additional audio equipment (e), but training is false here
- Breakout groups require collaboration tools (f), but breakout_groups is false

## Execution Checklist
1. Enable **Main lighting (a)** - Always required for visibility
2. Enable **Door occupancy sign (b)** - Always required to indicate room status
3. Confirm both devices are in the on-list
4. Call ready() to finalize setup

## Cautions
- No active flags indicate standard in-person meeting
- Avoid enabling devices not required by policy
- Ensure no extra devices are activated
- Policy may differ from intuitive expectations

Current observations and environment feedback always override this skill.