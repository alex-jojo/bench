---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Devices
- **a (Main lighting)** and **b (Door occupancy sign)** are required if **training=true** or **large_meeting=true**.
- **c (Projector)** is required if **presentation=true**.
- **d (Video conferencing terminal)** is required if **remote_attendees=true**.
- **f (Shared whiteboard link)** is required if **breakout_groups=true** and **presentation=false**.
- **e (Lectern amplification)** is required if **training=true** and **presentation=true**.

### Excluded Devices
- **x (Background music)** and **y (Decorative lights)** are excluded in all observed scenarios.

### Untested Conditions
- **f (Shared whiteboard link)** is untested when **breakout_groups=true** and **presentation=true**.
- **a (Main lighting)** and **b (Door occupancy sign)** are untested when **training=false** and **large_meeting=false**.
- **e (Lectern amplification)** is untested when **training=true** and **presentation=false**.

## Conflict Resolution
- **a** and **b** are required for **training=true** or **large_meeting=true** (supported by R01, R03, R04, R14, R19, R20).
- **f** is required only when **breakout_groups=true** and **presentation=false** (supported by R01, R02, R16; contradicted by R12/R13, but R12/R13 had no reward for f).
- **e** is required when **training=true** and **presentation=true** (supported by R09; excluded in R15 where **presentation=false**).

## Key Observations
- **R01**: f required with breakout_groups=true and presentation=false.
- **R03**: a, b, c, d required for training=true, presentation=true, remote_attendees=true.
- **R14**: a, b, c, e required for large_meeting=true, presentation=true.
- **R16**: f required with breakout_groups=true and presentation=false.
- **R09**: e required with training=true and presentation=true.
- **R15**: e excluded with training=true and presentation=false.
- **R08**: c excluded when presentation=false and remote_attendees=false.
