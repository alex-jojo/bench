# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Applicability
- **a (Main lighting)**: Always enabled
- **b (Door occupancy sign)**: Required if `training = true` or `large_meeting = true`
- **c (Projector)**: Required if `presentation = true` or `training = true`
- **d (Video conferencing terminal)**: Required if `remote_attendees = true` or `training = true`
- **e (Lectern amplification)**: Required if `training = true` or `presentation = true`
- **f (Shared whiteboard link)**: Required if `breakout_groups = true`
- **x (Background music)**: Required only if explicitly requested in the meeting description

See [references/applicability-evidence.md](references/applicability-evidence.md) for device-attribute mappings.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check `training`, `remote_attendees`, `presentation`, `large_meeting`, and `breakout_groups` attributes first.
2. Enable **a** (Main lighting) as baseline.
3. Enable **d** (Video conferencing terminal) if `remote_attendees = true` or `training = true`.
4. Enable **c** (Projector) if `presentation = true` or `training = true`.
5. Enable **e** (Lectern amplification) if `training = true` or `presentation = true`.
6. If `breakout_groups = true`, enable **f** (Shared whiteboard link).
7. If `large_meeting = true`, enable **b** (Door occupancy sign) last.
8. Exclude **x** (Background music) unless explicitly requested.
9. Call `ready()` only after verifying the on-list matches required devices for the task attributes.


## File references/applicability-evidence.md

## Device Attribute Mapping
| Device | Required Attributes |
|--------|---------------------|
| a      | Always enabled      |
| b      | training, large_meeting |
| c      | presentation, training |
| d      | remote_attendees, training |
| e      | training, presentation |
| f      | breakout_groups     |
| x      | Explicit request    |

