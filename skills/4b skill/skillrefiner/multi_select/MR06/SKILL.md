---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Main lighting)** is always required.
- **b (Door occupancy sign)** is always required.
- **c (Projector)** is required when **presentation** is true or **training** is true.
- **d (Video conferencing terminal)** is required when **remote_attendees** is true.
- **e (Lectern amplification)** is required when **presentation** is true.
- **f (Shared whiteboard link)** is required when **breakout_groups** is true.
- **x (Background music)** and **y (Decorative lights)** are never required.

## Key Observations
- **MR06/R05**: b is enabled for remote_attendees (true), but policy requires it always.
- **MR06/R06**: c is not enabled despite training (true) and presentation (true), suggesting conditional requirements.
- **MR06/R14**: b is enabled but not required, indicating policy overrides attributes.

## Conflicts
- **b (Door sign)**: Always required per policy, but sometimes not needed in attributes.
- **c (Projector)**: Required for presentation/training, but not always enabled in training with breakout groups.

## Confidence
0.8