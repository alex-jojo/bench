# Complete skill directory

## File SKILL.md

---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device Requirements by Attribute
- **a (Main lighting)**: Required when `training=true` (R13/R20) or `large_meeting=true` (R11/R16)
- **b (Door occupancy sign)**: Required when `training=true` (R13/R20) or `large_meeting=true` AND `remote_attendees=true` (R11)
- **c (Projector)**: Required when `presentation=true` (R16/R20)
- **d (Video conferencing terminal)**: Required when `remote_attendees=true` (R11/R16) or `training=true` AND `breakout_groups=true` (R13)
- **e (Lectern amplification)**: Required when `presentation=true` (R16/R20) or `training=true` AND `large_meeting=true` (R11)
- **f (Shared whiteboard link)**: Required when `breakout_groups=true` (R13) or `training=true` (R13/R20)
- **x (Background music), y (Decorative lights)**: Never required.

### Validation Checkpoints
1. Parse attributes: presentation, remote_attendees, training, large_meeting, breakout_groups.
2. Enable devices per attribute rules (see [references/applicability-evidence.md](references/applicability-evidence.md)).
3. Exclude devices not explicitly required by attributes.
4. Confirm on-list matches policy before calling `ready()`.

## Procedure

### Unified Setup Procedure
1. Parse initial request to determine attribute values (presentation, large_meeting, remote_attendees, training, breakout_groups)
2. Apply rules in this order:
   a. If `training=true`: Enable a (main lighting) and b (door occupancy sign)
   b. If `presentation=true`: Enable c (projector) and e (lectern amplification)
   c. If `remote_attendees=true`: Enable d (video conferencing terminal)
   d. If `large_meeting=true`: Enable a (main lighting) and b (door occupancy sign) if remote_attendees=true
   e. If `breakout_groups=true`: Enable f (shared whiteboard link)
3. Verify all required devices are enabled per rules
4. Call `ready()` only when on-list matches required devices
5. If uncertain, verify against [applicability-evidence.md](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed device requirements based on historical success records
---
# Device Applicability Evidence

## Training Sessions
- **Main lighting (a)**: Required when `training=true` (R13/R20)
- **Door occupancy sign (b)**: Required when `training=true` (R13/R20)
- **Lectern amplification (e)**: Required when `training=true` AND `presentation=true` (R16/R20)

## Large Meetings
- **Main lighting (a)**: Required when `large_meeting=true` (R11/R16)
- **Door occupancy sign (b)**: Required when `large_meeting=true` AND `remote_attendees=true` (R11)

## Presentations
- **Projector (c)**: Required when `presentation=true` (R16/R20)
- **Lectern amplification (e)**: Required when `presentation=true` (R16/R20)

## Remote Attendance
- **Video conferencing terminal (d)**: Required when `remote_attendees=true` (R11/R16)

## Breakout Groups
- **Shared whiteboard link (f)**: Required when `breakout_groups=true` (R13)

## General Rules
- All training bookings start with devices off (historical record)
- `x` (Background music) and `y` (Decorative lights) are never required.

