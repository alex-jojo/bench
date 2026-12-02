---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

If presentation is true, device 'a' (projector) and 'i' (screen) must be on.
If large_meeting is true, device 'g' (audio system) must be on.
When breakout_groups is true, devices 'f' (whiteboard), 'x' (table), and 'y' (cables) must be on. When training is true and breakout_groups is true, device 'z' (interactive panel) must be on.
For remote_attendees: device 'h' (webcam) must be on.
For training: device 'c' (laptop stations) must be on.
If training is true and breakout_groups is true, device 'x' must be on.
Devices not required by any attribute must be off.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify initial device states against policy requirements.
2. For each device: if policy requires it on and it's off, turn on; if policy requires it off and it's on, turn off.
3. After adjusting a device, confirm it matches the target state before proceeding.
4. Prioritize devices required by multiple attributes (e.g., training + breakout_groups).
5. Only adjust devices that are in the wrong state.
6. Call ready() once all devices match the target configuration.
