---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence. Training sessions always require main lighting (a) and door occupancy sign (b). Remote attendees require video conferencing terminal (d). Presentations require projector (c) and lectern amplification (e). Breakout groups require shared whiteboard link (f). Large meetings require door occupancy sign (b) and main lighting (a). Background music (x) and decorative lights (y) are excluded.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device requirements
- **a (Main lighting)**: Required for training=true or large_meeting=true (MR09/R06, R09, R16, R20). Always enabled for training sessions.
- **b (Door occupancy sign)**: Required for training=true or large_meeting=true (MR09/R01, R06, R16, R20). Enabled for in-person attendance.
- **c (Projector)**: Required for presentation=true (MR09/R03, R07, R09, R14). Not needed for training without presentation.
- **d (Video conferencing terminal)**: Required for remote_attendees=true (MR09/R01, R04, R14). Also required for training=true (MR09/R06, R09, R16).
- **e (Lectern amplification)**: Required for presentation=true or training=true (MR09/R09, R10, R14). Always enabled for training sessions.
- **f (Shared whiteboard link)**: Required for breakout_groups=true (MR09/R14, R16). Enabled for collaborative training.
- **x (Background music)**: Excluded (MR09/R03, R05, R11).
- **y (Decorative lights)**: Excluded (MR09/R05, R11, R15).

### Conflict resolution
- Training sessions override conflicting conditions (e.g., d for remote_attendees vs. training). 
- Large_meeting and breakout_groups conditions are additive. 
- Presentation and training requirements are separate triggers for e and c.

### Implementation
Enable devices in this order: a, b, d, e, c, f. Confirm readiness with ready() after all required devices are enabled. Avoid enabling x or y. 

