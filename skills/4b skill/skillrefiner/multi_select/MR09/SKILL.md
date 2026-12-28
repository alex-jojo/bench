---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Rules
- **Main lighting (a)** is always required.
- **Door occupancy sign (b)** is not required by any attribute combination.
- **Projector (c)** is required when **presentation** is true.
- **Video conferencing terminal (d)** is required when **remote_attendees** is true.
- **Lectern amplification (e)** is required when **presentation** is true.
- **Shared whiteboard link (f)** is required when **breakout_groups** is true.

## Exceptions
- **Shared whiteboard link (f)** is not required when **training** is false and **presentation** is false.
- **Video conferencing terminal (d)** is not required when **remote_attendees** is false and **training** is false.

## Key Observations
- MR09/R01: a, b, d enabled for remote_attendees true.
- MR09/R03: d enabled but failed due to remote_attendees false.
- MR09/R06: d enabled for training true despite remote_attendees false.
- MR09/R17: d not enabled for training true.
- MR09/R15: f not enabled for breakout_groups true.

