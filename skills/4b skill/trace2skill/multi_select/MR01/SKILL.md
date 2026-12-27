# Complete skill directory

## File SKILL.md

---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Map attributes to devices:
- training: enable projector (c) and shared whiteboard link (f)
- breakout_groups: enable shared whiteboard link (f)
- presentation: enable projector (c) and lectern amplification (e)
- remote_attendees: enable video conferencing terminal (d)
- large_meeting: enable background music (x)
- (special case) breakout_groups + presentation: enable shared whiteboard link (f) even if not explicitly required by other attributes

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify breakout_groups is true ➝ enable f (shared whiteboard link)
2. Check presentation ➝ enable c (projector) and e (lectern amplification) if true
3. Confirm remote_attendees ➝ enable d (video conferencing terminal) if true
4. Assess large_meeting ➝ enable x (background music) if true
5. Use ready() only when all required devices are enabled

Link to [applicability-evidence.md](references/applicability-evidence.md) for detailed conditions on device f


## File references/applicability-evidence.md

## Breakout Group and Presentation Requirements

The shared whiteboard link (f) is required for breakout groups and presentations. Enable it when both breakout_groups and presentation are true according to the venue's fixed setup policy.

