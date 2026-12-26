# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for room booking when `large_meeting = true` and other attributes are false.

## Possible Strategies
Evaluate each device against the booking's attributes using attribute-based rules, enable required devices sequentially, then confirm readiness.

## Retrieved Lessons
- **device-requirement-attributes** provides general rules: main lighting (a) is always required, door occupancy sign (b) is required for large meetings, and other devices depend on specific attributes.
- **multi-select-mr12-r20** suggests enabling a, b, and e for large meetings, but this may have been under different conditions (e.g., training = true).

## Execution Checklist
1. **Enable Main lighting (a)** - Always required regardless of other attributes.
2. **Enable Door occupancy sign (b)** - Required when `large_meeting = true`.
3. **Verify no other devices are needed** - Since `presentation = false`, `remote_attendees = false`, `training = false`, and `breakout_groups = false`, no other devices (c, d, e, f, x, y) are required.
4. **Confirm readiness** - Use `ready()` after enabling a and b.

## Cautions
- Do not assume device necessity based on names; follow policy rules strictly.
- Ensure no extra devices are enabled (e.g., e is only required if training = true).
- Verify attribute combinations before enabling devices.

Current observations and environment feedback always override this skill.