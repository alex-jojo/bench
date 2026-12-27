---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

1. If training is true and remote_attendees is true: enable d (Video conferencing terminal). Do not enable other devices in this scenario.
2. If training is true and remote_attendees is false: enable c (projector) and e (lectern amplification)
3. If breakout_groups is true: enable f (shared whiteboard link) or x (background music)
4. If large_meeting is true and remote_attendees is false: enable a (main lighting)
5. If presentation is true: enable e (lectern amplification)
6. If remote_attendees is true: enable d (Video conferencing terminal) and b (Door occupancy sign)
7. Do not enable x (background music) unless breakout_groups is true
8. Do not enable y (decorative lights) unless large_meeting is false and training is false

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check if training is true and remote_attendees is true → enable d (Video conferencing terminal)
2. Check if training is true and remote_attendees is false → enable c (projector) and e (lectern amplification)
3. Check if breakout_groups is true → enable f (shared whiteboard link) or x (background music)
4. Check if large_meeting is true and remote_attendees is false → enable a (main lighting)
5. Check if presentation is true → enable e (lectern amplification)
6. Check if remote_attendees is true → enable b (Door occupancy sign)
7. Disable all other devices unless explicitly required by the task attributes
8. Call ready() only when the on-list matches the policy exactly
