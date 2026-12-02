---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Devices are on if required by **up to two attributes** (e.g., presentation + remote_attendees). Specific device mappings:
- Presentation: Turn on 'a' and 'c'
- Remote attendees: Turn on 'x'
- Training: Turn on 'b'
- Large meeting: Turn on 'd'
- Breakout groups: Turn on 'e'
Always verify initial states against policy requirements and attribute dependencies (presentation > remote_attendees > training).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Read initial device states from observation.
2. For each device: if attributes require it to be on and it's off → turn on; if attributes require it off and it's on → turn off.
3. Prioritize first-time corrections (reward signals) for devices in initial state mismatch.
4. Configure devices in attribute dependency order (presentation > remote_attendees > training) to avoid conflicts.
5. Confirm final on-list matches target state before calling ready().


For detailed device mappings and attribute relationships, see device-mappings.md.## References

For detailed device mappings and attribute relationships, see device-mappings.md.