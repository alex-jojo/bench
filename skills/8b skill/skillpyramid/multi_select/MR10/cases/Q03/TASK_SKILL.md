# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations using attribute-based requirements and foundational setup.

## Possible Strategies
1. Enable foundational lighting and occupancy devices first
2. Add presentation equipment based on presentation attribute
3. Add collaboration tools based on breakout groups attribute
4. Confirm final configuration with readiness check

## Retrieved Lessons
- Foundational setup requires main lighting (a) and door occupancy sign (b) for all configurations
- Presentations require projector (c) when presentation = true
- Breakout groups require shared whiteboard link (f) when breakout_groups = true
- Video conferencing terminal (d) and lectern amplification (e) are excluded when remote_attendees = false and training = false

## Execution Checklist
1. Enable main lighting (a) - Required for all setups
2. Enable door occupancy sign (b) - Required for all setups
3. If presentation = true, enable projector (c) - Confirmed in current request
4. If breakout_groups = true, enable shared whiteboard link (f) - Confirmed in current request
5. Call ready() to confirm final configuration

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees = false
- Avoid adding unnecessary devices like background music (x) or decorative lights (y)
- Always verify device requirements against policy rather than request description
- Ensure foundational devices (a, b) are enabled before adding specialized equipment

Current observations and environment feedback always override this skill.