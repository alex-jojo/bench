# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a fixed policy based on meeting attributes, ensuring only required devices are enabled.

## Possible Strategies
1. Use attribute-based rules to determine required devices
2. Verify against historical records and policy constraints
3. Confirm room readiness with exact device matching

## Retrieved Lessons
- **attribute-based-device-activation**: Devices are evaluated strictly by attributes, not by name. Video conferencing terminal (d) is required when remote_attendees=true.
- **multi-select-mr03-r10**: Main lighting (a) is sometimes required but only when large_meeting=true or as a default. For this case, remote_attendees=true and other attributes are false.

## Execution Checklist
1. Check current attributes: remote_attendees=true, others false
2. Enable video conferencing terminal (d) as required for remote_attendees
3. Do not enable other devices (a, b, c, e, f, x, y) as no other attributes are true
4. Confirm with ready() after enabling required device

## Cautions
- Never assume device requirements based on name matches (e.g., "video conferencing" in d)
- Follow fixed policy strictly; do not enable devices without explicit attribute justification
- Verify that no extra devices are enabled (task failure occurs with extras)

Current observations and environment feedback always override this skill.