---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use the five booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device states:

- **Training**: Turn on devices 'a', 'b', 'c', 'd', 'j'; turn off 'x', 'z', 'y'
- **Large meeting**: Turn on devices 'c', 'd', 'f', 'x'; turn off 'e', 'g', 'h'
- **Breakout groups**: Turn on device 'b', 'd', 'f'; turn off 'y', 'z'
- **Remote attendees**: Turn on devices 'd', 'f', 'i'; turn off 'x', 'z'
- **Presentation**: Turn on device 'e'; turn off 'c', 'd', 'j'
- **Device-specific overrides**: 'y' must be on for remote_attendees, off for breakout_groups; 'b' is on only when remote_attendees and breakout_groups are false; 'd' is on only when training is false.
- Always verify device states against initial on-list before adjustment.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify current device states against initial on-list and booking attributes.
2. For each device:
   a. Apply policy rules based on attributes (e.g., 'y' on for remote_attendees, off for breakout_groups).
   b. Use set_device() to toggle only if current state differs from target.
3. Sequentially manage devices: turn off unnecessary first, then activate required.
4. Confirm final on-list matches target configuration (no extra devices on, no missing devices).
5. Call ready() exactly once when all required devices are on and others are off.
