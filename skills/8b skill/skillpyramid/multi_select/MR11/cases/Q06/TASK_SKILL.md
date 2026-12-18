# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup based on attributes like remote attendance and breakout groups, then confirm room readiness.

## Possible Strategies
1. **Analyze Attributes**: Check `remote_attendees` and `breakout_groups` flags.
2. **Enable Devices**: Activate devices based on fixed setup policy for the specified attributes.
3. **Confirm Readiness**: Use `ready()` to finalize the configuration.

## Retrieved Lessons
- **Remote attendees (true)** require the video conferencing terminal (d) for remote participation.
- **Breakout groups (true)** necessitate the shared whiteboard link (f) for collaboration.
- **Main lighting (a)** is always required for visibility.
- **Door occupancy sign (b)** indicates room occupancy, critical for remote sessions.

## Execution Checklist
1. **Enable Video Conferencing Terminal**: `enable_device("d")` to support remote attendees.
2. **Enable Main Lighting**: `enable_device("a")` for visibility.
3. **Enable Door Occupancy Sign**: `enable_device("b")` to signal room usage.
4. **Enable Shared Whiteboard Link**: `enable_device("f")` for breakout group collaboration.
5. **Confirm Readiness**: `ready()` to finalize the setup.

## Cautions
- Avoid enabling devices not tied to the current attributes (e.g., projector (c) or decorative lights (y)).
- Ensure no extraneous devices are activated; strictly follow the policy rules.
- Verify each device's relevance to the specific combination of attributes.

Current observations and environment feedback always override this skill.