# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provision required devices for a meeting with breakout groups and remote attendees, ensuring alignment with booking attributes and venue policy.

## Possible Strategies
- Enable main lighting (always required by fixed setup policy)
- Activate shared whiteboard link for breakout groups
- Enable video conferencing terminal for remote attendees
- Use fixed setup policy to enable door occupancy sign if untested

## Retrieved Lessons
- "enable-devices-based-on-attributes": Always enable main lighting (a) and use attributes to determine other devices
- "multi-select-mr07-r15": Breakout groups require shared whiteboard link (f)
- "multi-select-mr07-r12": Remote attendees need video conferencing terminal (d)

## Execution Checklist
1. Enable main lighting (a) - always required by fixed setup policy
2. Enable door occupancy sign (b) - enabled by default if untested per venue policy
3. Enable video conferencing terminal (d) - required for remote attendees
4. Enable shared whiteboard link (f) - required for breakout groups
5. Call ready() after all required devices are enabled

## Cautions
- Do not assume devices are required based on names alone
- Follow venue policy for always-required devices (e.g., b)
- Ensure no unnecessary devices are enabled
- Current observations and environment feedback always override this skill