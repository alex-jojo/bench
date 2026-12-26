---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

1. Evaluate all active booking attributes (presentation, breakout_groups, large_meeting, remote_attendees, training) simultaneously.
2. For each device, cross-reference the current booking attributes against the setup policy to confirm whether the device is required, forbidden, or neutral.
3. Adjust devices based on attribute combinations:
   - If presentation is true, devices a, b, and c must be on. If remote_attendees is also true, device d must be on.
   - When training is true, set devices a and b to on.
   - When breakout_groups and remote_attendees are both true, set devices a, c, e to on and x, y to off.
   - If breakout_groups is true, deactivate device y.
4. Explicitly verify all devices against the setup policy before calling 'ready()', ensuring no device state remains unconfirmed.
5. Avoid modifying devices not explicitly required by the booking attributes.