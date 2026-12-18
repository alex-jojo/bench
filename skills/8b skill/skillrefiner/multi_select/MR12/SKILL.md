---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device Requirements

## Always Required
- **a (Main lighting)**: Always enabled as a default.
- **b (Door occupancy sign)**: Always enabled as a default.

## Conditional Requirements
- **d (Video conferencing terminal)**: Enable if `remote_attendees` is true.
- **c (Projector)**: Enable if `presentation` is true.
- **e (Lectern amplification)**: Enable if `presentation` is true (training sessions require this for presentations).
- **f (Shared whiteboard link)**: Enable if `breakout_groups` is true.

## Exclusions
- **b (Door occupancy sign)**: Excluded when `large_meeting` is false (contradicted by MR12/R10, but resolved via policy precedence).

# Policy Conflicts
- **e (Lectern amplification)**: Required only for presentations, not standalone training (conflict in MR12/R16 resolved via presentation attribute).
- **f (Shared whiteboard link)**: Required for breakout_groups, but not when `presentation` is true (MR12/R17).

# Implementation
1. Enable `a` and `b` first as defaults.
2. Check `remote_attendees` to enable `d`.
3. Check `presentation` to enable `c` and `e`.
4. Check `breakout_groups` to enable `f`.
5. Confirm room is ready with `ready()`.

# Key Observations
- MR12/R03: `a`, `b`, `c`, `d` enabled for `presentation` and `remote_attendees`.
- MR12/R12: `a`, `b`, `d`, `f` enabled for `large_meeting` and `breakout_groups`.
- MR12/R14: `a`, `b`, `c`, `e` enabled for `large_meeting` and `presentation`.
- MR12/R16: `a`, `b`, `d`, `f` enabled for `training` and `remote_attendees`.
- MR12/R17: `f` enabled for `breakout_groups` despite `presentation` being false.

