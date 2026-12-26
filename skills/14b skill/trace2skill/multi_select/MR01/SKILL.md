# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device Requirements by Attribute
Refer to [Applicability Evidence](references/applicability-evidence.md) for detailed mappings. Key rules:
- **a (Main lighting)** and **b (Door occupancy sign)**: Always required for all bookings.
- **c (Projector)**: Required if `presentation=true` or `training=true`.
- **e (Lectern amplification)**: Required if `training=true`.
- **d (Video conferencing terminal)**: Required if `remote_attendees=true`.
- **f (Shared whiteboard link)**: Required if `breakout_groups=true`.
- **x (Background music)** and **y (Decorative lights)**: Never required unless explicitly stated in policy.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Step-by-Step Validation
1. Always enable **a (Main lighting)** and **b (Door occupancy sign)** first.
2. Parse the request's attributes (presentation, remote_attendees, training, breakout_groups, large_meeting).
3. Consult [Applicability Evidence](references/applicability-evidence.md) to determine required devices.
4. Enable devices sequentially using `enable_device()`.
5. Monitor reward feedback: discard devices with 0 reward.
6. Confirm the on-list matches the policy (only required devices enabled) before calling `ready()`.

### Verification Steps
- Check `remote_attendees` before enabling d.
- Confirm `breakout_groups` before enabling f.
- Skip y/x unless explicitly required.
- Do not assume f is required unless breakout_groups=true.
- Always include a and b regardless of other attributes.


## File references/applicability-evidence.md

# Applicability Evidence

## Always Required
- **a**: Main lighting (required for all sessions)
- **b**: Door occupancy sign (required for all sessions)

## Conditional Requirements
### When presentation=true
- **c**: Projector
- **e**: Lectern amplification

### When remote_attendees=true
- **d**: Video conferencing terminal

### When breakout_groups=true
- **f**: Shared whiteboard link

### When training=true
- **e**: Lectern amplification
- **c**: Projector (if presentation=true)

### When large_meeting=true
- **a**: Main lighting (already always required)
- **b**: Door occupancy sign (already always required)

### When breakout_groups=true ∧ training=true
- **f**: Shared whiteboard link (observed in R03 success trajectory)

### Notes
- **x (Background music)** and **y (Decorative lights)** are never required unless explicitly stated.

