# Complete skill directory

## File SKILL.md

---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Core Rules
- **Training sessions**: Always enable a (Main lighting), b (Door occupancy sign), d (Video conferencing terminal), and f (Shared whiteboard link)

### Attribute-based Rules
- Enable a (Main lighting) and b (Door occupancy sign) when `large_meeting=true`
- Enable f (Shared whiteboard link) when `breakout_groups=true`
- Enable c (Projector) when `presentation=true`
- Enable d (Video conferencing terminal) when `remote_attendees=true`
- Exclude e (Lectern amplification) if `training=false`
- Exclude x (Background music) and y (Decorative lights) unless explicitly requested in the task

## Procedure

### Validation Steps
1. Check if `training=true` and enable a, b, d, f unconditionally
2. Check attributes: presentation, large_meeting, remote_attendees, breakout_groups
3. Enable devices per applicability rules:
   - a and b if `large_meeting=true`
   - c if `presentation=true`
   - d if `remote_attendees=true`
   - f if `breakout_groups=true`
4. Exclude e (Lectern amplification) if `training=false`
5. Verify no excluded devices (x, y, e) are enabled
6. Confirm on-list matches required devices
7. Call `ready()` only when all policy-derived devices are enabled

See [references/policy-matrix.md](references/policy-matrix.md) for detailed edge cases and [references/attribute-device-mapping.md](references/attribute-device-mapping.md) for attribute-device mappings


## File references/attribute-device-mapping.md

```markdown
# Attribute-Device Mapping

**presentation (true):**
- c (Projector)
- f (Shared whiteboard link)

**remote_attendees (true):**
- d (Video conferencing terminal)

**training (true):**
- a (Main lighting)
- b (Door occupancy sign)
- d (Video conferencing terminal)
- f (Shared whiteboard link)

**breakout_groups (true):**
- a (Main lighting)
- b (Door occupancy sign)
- f (Shared whiteboard link)

**large_meeting (true):**
- a (Main lighting)
- b (Door occupancy sign)

*Note: Devices are required only when their corresponding attribute is true, with training overrides taking precedence. Exclude e, x, y unless explicitly requested.*
```

## File references/policy-matrix.md

```markdown
# Detailed Policy Matrix

## Training Sessions
- **a (Main lighting):** Always required
- **b (Door occupancy sign):** Always required
- **d (Video conferencing terminal):** Always required
- **f (Shared whiteboard link):** Always required

## Large Meetings
- **a (Main lighting):** Required if `breakout_groups=true`
- **b (Door occupancy sign):** Required if `breakout_groups=true`

## Presentations
- **c (Projector):** Required if `presentation=true`
- **f (Shared whiteboard link):** Required if `presentation=true`

## Remote Attendance
- **d (Video conferencing terminal):** Required if `remote_attendees=true`

## Exclusions
- **e (Lectern amplification):** Only required if `presentation=true` and `training=false`
- **x (Background music):** Never required
- **y (Decorative lights):** Only required if explicitly stated in the task
```

