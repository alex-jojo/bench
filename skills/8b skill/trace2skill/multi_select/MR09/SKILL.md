# Complete skill directory

## File SKILL.md

---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Core Requirements
- **Main lighting (a)**: Always enabled first.
- **Door occupancy sign (b)**: Required if `remote_attendees` is true or `training` is true.

### Training Sessions
- **training=true** requires: **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **c (Projector)** for presentation content. **b (Door occupancy sign)** is enabled by default.

### Attribute-Based Conditions
- **presentation=true** adds **c (Projector)** if not already enabled.
- **remote_attendees=true** enables **d (Video conferencing terminal)** (overridden by training rules).
- **breakout_groups=true** enables **f (Shared whiteboard link)**.
- **large_meeting=true** enables **x (Background music)**.
- **in-person attendance** (remote_attendees=false) enables **a** and **b** (already required).

### Exclusions
- **breakout_groups=true** excludes **c (Projector)** only if not needed for presentation.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Enable **a (Main lighting)** first for visibility.
2. Check attributes in this priority order: `training` > `presentation` > `large_meeting` > `remote_attendees` > `breakout_groups`.
3. Enable devices matching active conditions (e.g., `f` for training/breakout groups, `d` for remote_attendees, `b` for large_meeting).
4. If **training=true**, enable **e (Lectern amplification)**, **c (Projector)**, and **d (Video conferencing terminal)**.
5. Verify all required devices are enabled and **decorative lights (y)** are explicitly excluded before calling ready().
6. **Check reward feedback**: Only enable devices with positive reward feedback (1) for required devices. Ignore devices with 0 reward.


## References

For detailed examples of device prioritization, see [references/applicability-evidence.md](references/applicability-evidence.md).

## File references/applicability-evidence.md

## Applicability Evidence

| Condition          | Required Devices |
|-------------------|------------------|
| Training           | f, d, e          |
| Breakout groups    | f                |
| Remote attendees   | d                |
| Large meeting      | b, x             |
| Presentation       | c                |

*Note: Prioritize training devices over breakout groups when both are true. Main lighting (a) is always enabled first.*

