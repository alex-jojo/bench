---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence to determine device requirements.

## Procedure

### Device Requirements
- **Main lighting (a)** is always required.
- **Door occupancy sign (b)** is required when `large_meeting` is true or `remote_attendees` is true.
- **Projector (c)** is required when `presentation` is true.
- **Video conferencing terminal (d)** is required when `remote_attendees` is true or `training` is true.
- **Lectern amplification (e)** is required when `training` is true or `presentation` is true.
- **Shared whiteboard link (f)** is required when `breakout_groups` is true.

### Exclusions
- **Background music (x)** and **Decorative lights (y)** are excluded unless explicitly tied to attributes (e.g., `remote_attendees` for b).

### Conflicts
- **Device b (door occupancy sign)** is required for `large_meeting` or `remote_attendees`, not for breakout groups or training alone.
- **Device d (video conferencing terminal)** is required for `training` even without `remote_attendees` (confirmed by MR08/R16, MR08/R17).
- **Device e (lectern amplification)** is required for `training` or `presentation`, not solely for `large_meeting` (MR08/R11 shows e enabled without presentation).

## Key Observations
- **MR08/R03, R08, R13, R18**: Confirm a is always required.
- **MR08/R04, R05, R16**: b is required for `large_meeting` or `remote_attendees`.
- **MR08/R01, R03, R17**: d is required for `remote_attendees` or `training`.
- **MR08/R03, R13, R18**: e is required for `training` or `presentation`.
- **MR08/R13, R14, R19**: f is required for `breakout_groups`.
- **MR08/R02, R16**: d is not required for in-person-only meetings without `training` or `remote_attendees`.

## Confidence
0.95
