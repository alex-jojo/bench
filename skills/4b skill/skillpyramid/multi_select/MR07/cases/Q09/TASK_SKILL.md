# Setup for Training with Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices for a training session with a large group based on booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for training and large meeting attributes.
2. Enable devices according to fixed setup policy and attribute-based requirements.
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- Always enable main lighting (a) as it is always required.
- Training requires projector (c) and lectern amplification (e).
- Large meeting may require door occupancy sign (b) per fixed setup policy.
- Shared whiteboard link (f) is not needed as breakout_groups is false.
- Video conferencing terminal (d) is not needed as remote_attendees is false.
- Background music (x) and decorative lights (y) are not required.

## Execution Checklist
1. Enable main lighting (a) to ensure basic lighting.
2. Enable projector (c) for training sessions.
3. Enable lectern amplification (e) for audio needs.
4. Enable door occupancy sign (b) per fixed setup policy.
5. Confirm room readiness with `ready()` after all devices are enabled.

## Cautions
- Avoid assuming device requirements from attribute names; verify against fixed setup policy.
- Only enable devices explicitly tied to attributes or fixed setup policy.
- Ensure no unnecessary devices are enabled (e.g., background music, decorative lights).
- Confirm all required devices are enabled before calling `ready()`.