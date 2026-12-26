# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with remote attendees (`remote_attendees: true`) using attribute-based rules and historical patterns.

## Possible Strategies
Evaluate attributes (`remote_attendees`, `presentation`, `training`, etc.) against historical patterns to determine required devices. Enable each required device individually before confirming readiness.

## Retrieved Lessons
- **multi-select-mr02-r16**: Enables devices for large meetings with remote attendees using shared attribute-based rules (e.g., device d for `remote_attendees`).
- **multi-select-mr02-r20**: Provisional Skill for Training Bookings with Remote Attendees (Revised) shows unconditional enablement of devices a and b in training scenarios, but this is not applicable here since `training: false`.
- **multi-select-mr02-r07**: Room setup with attribute-based device delegation highlights shared logic for enabling devices d (video conferencing) when `remote_attendees: true`.

## Execution Checklist
1. **Analyze attributes**: Confirm `remote_attendees: true` and other attributes (`presentation`, `training`, `large_meeting`, `breakout_groups`) are false.
2. **Enable required devices**:
   - Enable device **d** (Video conferencing terminal) as it is required when `remote_attendees: true`.
   - Do not enable other devices (a, b, c, e, f, x, y) since no other attributes are true.
3. **Confirm readiness**: Call `ready()` after enabling device d to confirm the room is ready.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "video conferencing terminal" does not automatically mean device d is needed unless `remote_attendees` is true).
- Avoid enabling unnecessary devices (e.g., a, b, c, e, f, x, y) to prevent failure.
- Ensure exactly one `ready()` call is reserved for final confirmation after all required devices are enabled.

Current observations and environment feedback always override this skill.