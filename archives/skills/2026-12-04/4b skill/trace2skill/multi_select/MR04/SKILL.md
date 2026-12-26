---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

For device 'a': on if training or breakout_groups is true. For device 'b': on if remote_attendees is true. For device 'x': on only when training is true. For device 'y': on when training, breakout_groups, or presentation is true. For device 'z': on only when large_meeting is true. All other devices should be off unless required by two attributes. Check initial states before adjusting any device.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Evaluate all booking attributes (training, large_meeting, remote_attendees, breakout_groups, presentation)
2. Apply device rules based on attribute combinations
3. Verify device states match policy requirements before finalizing
4. Use set_device() only for devices that conflict with policy rules
5. Confirm all required devices are on and others are off before calling ready()
6. Use the on-list to validate device states after each adjustment.
