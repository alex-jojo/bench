---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- If training is true, enable device a (Main lighting).
- If presentation is true, enable device c (Projector).
- If remote_attendees is true, enable device d (Video conferencing terminal).
- If breakout_groups is true, enable device f (Shared whiteboard link).
- If presentation is false and breakout_groups is false, enable device e (Lectern amplification).
- Device b (Door occupancy sign) is always required by venue policy.

## Exceptions
- Device x (Background music) and y (Decorative lights) are not required unless explicitly stated in the request.
- If a device is left off in a failed episode, it is not considered required.

## Key Observations
- MR11/R02: Device b is always required by venue policy.
- MR11/R12: Device a is required for training, and device b is always required.
- MR11/R18: Device e is required when presentation is false and breakout_groups is false.
- MR11/R05: Device f is required for breakout_groups.
- MR11/R01: Extra devices like b and x were enabled but not required, leading to failure.

## Conflicts Resolved
- Device b is always required regardless of attributes.
- Device e is required only when presentation and breakout_groups are false.
- Devices x and y are excluded unless explicitly needed.
