# Setup Meeting with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for remote meetings, ensuring only required devices are active based on booking attributes and venue policy.

## Possible Strategies
1. Identify devices required for remote_attendees and other attributes.
2. Enable necessary devices according to the fixed setup policy and booking attributes.
3. Confirm room readiness with exactly the required devices.

## Retrieved Lessons
- Always enable main lighting (a) as it is always required.
- Enable video conferencing terminal (d) for remote_attendees.
- Fixed setup devices like door occupancy sign (b) are enabled by default if untested, but only if they align with the policy.

## Execution Checklist
1. **Enable main lighting (a)**: Always required for any meeting.
2. **Enable video conferencing terminal (d)**: Required for remote_attendees.
3. **Check fixed setup policy**: Door occupancy sign (b) is enabled by default if untested, but not required here.
4. **Confirm room readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Policy may differ from expectations; verify device requirements against attributes and venue rules.
- Do not enable devices without clear policy justification.
- Ensure the on-list contains exactly the required devices to avoid failure.