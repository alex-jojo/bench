---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Check device initial state: if a device is on but should be off, turn it off. If a device is off but should be on, turn it on. Prioritize correcting devices that started in the wrong state. Map devices to attributes:
- 'a' and 'b' required when presentation is true
- 'c' required when remote_attendees is true
- 'd' required when training is true and large_meeting is true
- 'e' required when breakout_groups is true
- 'f' required when training is true and breakout_groups is true
- 'x' required when large_meeting is true
- 'y' required when breakout_groups is true
- 'z' required when large_meeting is true
Use reward feedback to identify switches needing correction.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify initial device states against target configuration.
2. For each device: if initial state ≠ target state, adjust based on booking attributes.
3. Apply attribute-specific rules (e.g., turn on 'a' for presentation, turn off 'y' for breakout_groups).
4. Ensure all required devices are on and non-required devices are off.
5. Check on-list after each device change.
6. Call ready() only when final on-list matches target state.
