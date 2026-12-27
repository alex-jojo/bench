# Device Assignment Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup based on booking attributes, with fixed policies overriding attribute-based decisions when necessary.

## Possible Strategies
1. **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
2. **Attribute-Specific Rules**: 
   - `training → e (Lectern amplification)`
   - `presentation → c (Projector)`
   - `remote_attendees → d (Video conferencing terminal)`
   - `large_meeting → a (Main lighting)`
   - `breakout_groups → f (Shared whiteboard link)`
3. **Exclude Unnecessary Devices**: 
   - `x (Background music)`, `y (Decorative lights)` unless explicitly required.

## Retrieved Lessons
- **Fixed Policy**: `b` is always enabled regardless of attributes.
- **Attribute Rules**: Devices are enabled only if their corresponding attribute is true.
- **Exclusion Rules**: Devices not tied to any true attribute are excluded.

## Execution Checklist
1. **Enable `b (Door occupancy sign)`** (fixed policy requirement).
2. **Check attributes**: All are false (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).
3. **Confirm no other devices are required** based on attributes.
4. **Call `ready()`** after enabling required devices.

## Cautions
- **Fixed Policy Override**: Always enable `b` even if attributes are false.
- **Attribute-Driven Devices**: Only enable devices if their corresponding attribute is true.
- **Exclusion of Unnecessary Devices**: Do not enable `x` or `y` unless explicitly required.
- **Trajectory Failures**: Extra devices (e.g., `b`, `d`, `y`) are not required and cause failure.

Current observations and environment feedback always override this skill.