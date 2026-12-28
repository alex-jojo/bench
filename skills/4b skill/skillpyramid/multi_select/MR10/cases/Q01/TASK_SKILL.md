# Device Selection for Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room by enabling devices based on booking attributes and venue policies.

## Possible Strategies
1. **Evaluate booking attributes** to identify required devices.
2. **Apply venue-fixed policies** for always-on devices (e.g., main lighting, door sign).
3. **Enable devices** sequentially based on attributes and policies.
4. **Confirm readiness** with the `ready()` call.

## Retrieved Lessons
- **Always-on devices**: Main lighting (a) and Door occupancy sign (b) are required regardless of attributes.
- **Attribute-based requirements**: Projector (c) is needed for presentations, video conferencing terminal (d) for remote attendees, etc.
- **Fixed policies override attributes**: Venue-specific rules may require devices even when attributes are false.

## Execution Checklist
- **Check attributes**: All are false (no presentation, remote attendees, training, large meeting, breakout groups).
- **Enable always-on devices**: `enable_device("a")`, `enable_device("b")`.
- **Confirm readiness**: `ready()`.

## Cautions
- **Venue policies**: Always-on devices (a, b) must be enabled regardless of attributes.
- **Attribute conflicts**: If attributes suggest a device is unnecessary, venue policies may override.
- **Avoid unnecessary devices**: Do not enable devices not explicitly required by attributes or policies.

Current observations and environment feedback always override this skill.