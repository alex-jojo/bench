# Complete skill directory

## File SKILL.md

---
name: mr10-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device-specific conditions
- **d (Video conferencing terminal)**: Required if `remote_attendees: true` or `training: true` (but excluded if `training: true` AND `remote_attendees: true` and `presentation: true`)
- **e (Lectern amplification)**: Required if `training: true` or `presentation: true` (but excluded if `training: true` AND `presentation: true` and `remote_attendees: true`)
- **f (Shared whiteboard link)**: Required if `training: true` OR `breakout_groups: true`
- **b (Door occupancy sign)**: Required if `large_meeting: true` but excluded if `training: true` AND `remote_attendees: true`
- **a (Main lighting)**: Required if `large_meeting: true` and `remote_attendees: false` OR `breakout_groups: true`
- **c (Projector)**: Required if `presentation: true` (but not required if `presentation: false` during `training: true`)
- **x/y (Background/decorative lights)**: Never required unless explicitly requested

### Validation
- enable_device reward=1 confirms device is required
- Final on-list must match policy-derived requirements

- [Applicability evidence](references/applicability-evidence.md)

## Procedure

1. Evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Enable devices per these priority rules:
   a. If `training: true` AND `presentation: true`: Enable a, b, c, d, e (unless overridden by exceptions)
   b. If `remote_attendees: true`: Enable d (and c if `presentation: true`)
   c. If `large_meeting: true`: Enable a and b (unless `training: true` AND `remote_attendees: true`)
   d. If `training: true` AND `breakout_groups: true`: Enable f
   e. If `training: true` AND `remote_attendees: true`: Enable d and e (unless overridden by rule 2a)
3. Verify each enable_device call shows reward=1
4. Confirm final on-list matches required devices (e.g., [a,b,c,d,e] for training+presentation)
5. Call `ready()` only when all conditions are satisfied

## Checklist for Training Sessions with Presentation
1. Verify `training: true` and `presentation: true` in the request.
2. Enable devices a, b, c, d, e sequentially.
3. Confirm no other devices are needed based on the fixed setup policy.
4. Call `ready()` only when all five devices are enabled and reward=1 for each.


## File references/applicability-evidence.md

# Applicability Evidence

**Policy Exceptions**:
- `b` (Door occupancy sign) excluded if `training: true` AND `remote_attendees: true`
- `e` (Lectern amplification) excluded if `training: true` AND `presentation: true` AND `remote_attendees: true`
- `c` (Projector) not required if `presentation: false` during `training: true`
- `a` (Main lighting) required only if `large_meeting: true` and `remote_attendees: false` OR `breakout_groups: true`

**Validation Rules**:
- enable_device reward=1 confirms device is required
- Final on-list must match policy-derived requirements exactly

