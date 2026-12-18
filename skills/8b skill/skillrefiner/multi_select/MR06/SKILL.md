---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence and fixed setup policy.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device requirements

## Main lighting (a)
Always required due to fixed setup policy. Enable this device first.

## Door occupancy sign (b)
Required if any of these conditions are true: large_meeting, remote_attendees, or training. This device is also required for training sessions regardless of other attributes.

## Projector (c)
Required if presentation is true. This device is also required for training sessions with presentation.

## Video conferencing terminal (d)
Required if remote_attendees is true. This device is also required for training sessions with remote_attendees.

## Lectern amplification (e)
Required if training is true. This device is also required for training sessions with presentation.

## Shared whiteboard link (f)
Required if breakout_groups is true. This device is also required for training sessions with breakout_groups.

## Background music (x) and Decorative lights (y)
Excluded in all observed cases. Do not enable these devices.

# Policy exceptions

## Overlapping conditions
If multiple conditions apply, prioritize the following order:
1. Training sessions override other conditions (e.g., 'e' and 'b' are required for training regardless of other attributes).
2. Large_meeting or remote_attendees override other conditions for 'b'.

## Unresolved cases
- The requirement for 'b' in training sessions without large_meeting or remote_attendees is unresolved but follows the fixed setup policy.
- The necessity of 'a' in non-training sessions is unresolved but follows the fixed setup policy.

# Implementation

1. Enable 'a' (Main lighting) first.
2. Enable other devices based on the conditions above.
3. Confirm the room is ready with `ready()` after enabling all required devices.

# Key observations
["MR06/R01": "Device 'a' is always required. 'b' is required for large_meeting. 'd' is required for remote_attendees. 'c' is required for presentation.", "MR06/R05": "Device 'a' is always required. 'b' is required for large_meeting. 'd' is required for remote_attendees. 'f' is required for breakout_groups.", "MR06/R15": "Device 'a' is always required. 'b' is required for large_meeting. 'd' is required for remote_attendees. 'e' is required for training. 'f' is required for breakout_groups.", "MR06/R17": "Device 'a' is always required. 'd' is required for remote_attendees. 'e' is required for training. 'b' is required for large_meeting.", "MR06/R07": "Device 'a' is always required. 'f' is required for breakout_groups. 'b' is required for training (unresolved condition)."]
