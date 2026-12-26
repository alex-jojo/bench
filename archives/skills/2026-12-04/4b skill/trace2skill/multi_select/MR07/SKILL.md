---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use the five attributes to determine device states:

- **Presentation**: Turn on 'a' if true
- **Remote attendees**: Device 'x' must remain on
- **Training**: Device 'y' on if true; device 'c' on if training is true and breakout_groups is false
- **Large meeting**: Device 'd' on if true; device 'e' on if breakout_groups is true
- **Breakout groups**: Device 'x' off if true; device 'e' on if true

If large_meeting and breakout_groups are true, devices 'e' and 'y' must remain on. Do not turn off any device that was initially on unless explicitly required by the policy.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. For each device:
   a. Check if it should be on based on attributes
   b. If current state != target, call set_device()
2. Verify all devices match the target configuration before calling ready()
3. Call ready() only after confirmation that all devices are in the correct state.
