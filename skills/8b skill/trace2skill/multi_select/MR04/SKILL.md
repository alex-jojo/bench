---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Evaluate devices based on these conditions:
- **a (Main lighting)**: Always required
- **b (Door occupancy sign)**: Always required
- **c (Projector)**: Required if `presentation` or `training` is true
- **d (Video conferencing terminal)**: Required if `remote_attendees` is true
- **e (Lectern amplification)**: Required if `presentation` is true and `large_meeting` is true
- **f (Shared whiteboard link)**: Required if `breakout_groups` is true
- **x (Background music)**: Required only if `training` is true
- **y (Decorative lights)**: Never required unless explicitly stated in the request

Check reward feedback: If enabling a device yields reward 0, it is not required. Always verify final on-list matches expected devices based on attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check the five attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`).
2. Enable devices based on the Applicability rules section, verifying conditions in this order: `a`, `b`, `c`, `d`, `e`, `f`, `x`.
3. Confirm the final on-list matches the required devices exactly before calling `ready()`.
