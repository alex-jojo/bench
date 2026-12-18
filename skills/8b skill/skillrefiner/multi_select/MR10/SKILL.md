---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence and resolve conflicts by prioritizing positive traces over negative ones. Always require main lighting (a). Training sessions (training=true) mandate devices a, b, d. Large_meeting=true requires devices a and b. Breakout_groups=true requires device f. Remote_attendees=true requires device d. Presentation=true requires device c if training is true, and device e if training is false.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device requirements
- **Main lighting (a)**: Always required for room readiness (confirmed in MR10/R01, R02, R06, R07, R11, R12, R15, R16, R17, R18, R19, R20).
- **Door occupancy sign (b)**: Required for large_meeting=true (MR10/R01, R06, R10, R11, R14, R15, R17) and training=true (MR10/R02, R07, R12, R15, R16).
- **Video conferencing terminal (d)**: Required for remote_attendees=true (MR10/R01, R03, R04, R10, R11, R13, R17, R18) and training=true (MR10/R02, R08, R09, R12, R15, R16).
- **Projector (c)**: Required for presentation=true and training=true (MR10/R08, R11, R12, R16) but not required for presentation=true without training (MR10/R02, R06, R10, R14).
- **Shared whiteboard link (f)**: Required for breakout_groups=true (MR10/R02, R10, R11, R19) but not required for breakout_groups=true without training (MR10/R05, R14).
- **Lectern amplification (e)**: Required for presentation=true and training=false (MR10/R13, R17) but not required for presentation=true and training=true (MR10/R02, R08, R12, R16).
- **Background music (x)**: Excluded in all traces (MR10/R03, R04, R05, R13, R14, R16, R18, R19, R20).
- **Decorative lights (y)**: Excluded in all traces (MR10/R03, R04, R05, R13, R14, R16, R18, R19, R20).

### Conflict resolution
- Device b (door occupancy sign) is required for large_meeting=true and training=true, but its necessity for remote_attendees=true remains unresolved. Prioritize large_meeting and training as primary triggers.
- Device d (video conferencing terminal) is required for training=true regardless of remote_attendees (MR10/R08, R09, R12, R15, R16), but its necessity for remote_attendees=true is confirmed in multiple traces.
- Device c (projector) is required for presentation=true and training=true, but not required for presentation=true without training. Prioritize training as a trigger for projector activation.
- Device f (shared whiteboard link) is required for breakout_groups=true and training=true, but not required for breakout_groups=true without training. Prioritize breakout_groups as a trigger for whiteboard link activation.
- Device e (lectern amplification) is required for presentation=true and training=false, but not required for presentation=true and training=true. Prioritize presentation as a trigger for lectern amplification when training is false.

### Implementation
Enable devices sequentially based on the following priority order: a, b, d, c, f, e. Confirm readiness with ready() after enabling all required devices. Exclude x and y unless explicitly indicated by other attributes.

