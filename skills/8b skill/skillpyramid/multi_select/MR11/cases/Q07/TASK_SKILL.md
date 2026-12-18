# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session based on meeting attributes and fixed venue policies.

## Possible Strategies
1. Enable devices based on the `training` attribute being true.
2. Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Device Enablement Logic**: 
  - `lectern amplification (e)` is required for training sessions (`training = true`).
  - Other devices like `projector (c)`, `video conferencing terminal (d)`, `main lighting (a)`, `door occupancy sign (b)`, `shared whiteboard link (f)`, `background music (x)`, and `decorative lights (y)` are not required in this configuration due to attribute values (`presentation = false`, `remote_attendees = false`, `large_meeting = false`, `breakout_groups = false`).

## Execution Checklist
1. **Enable `lectern amplification (e)`** since `training = true`.
2. **Call `ready()`** to confirm room readiness.

## Cautions
- Assumes `training` requires `lectern amplification (e)` based on attribute mapping.
- No other devices are required for this specific configuration.
- Ensure no extraneous devices are enabled.
Current observations and environment feedback always override this skill.