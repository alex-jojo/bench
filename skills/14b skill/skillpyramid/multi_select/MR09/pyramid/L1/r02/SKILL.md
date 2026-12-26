---
name: multi-select-mr09-r02
description: |
  Skill: Device Configuration for Breakout Groups
---

### Skill: Device Configuration for Breakout Groups

**Supported Rules:**
- **Door occupancy sign (b)** is required when the group is small (`large_meeting = false`). This was rewarded in the trajectory (R02), indicating it's necessary for small groups.
- **Main lighting (a)** is required in all cases, as it was rewarded and included in the final on-list.
- **Lectern amplification (e)** is required when breakout groups are used (`breakout_groups = true`). It was rewarded and included in the final on-list.
- **Projector (c)** is **not** required when no presentation is planned (`presentation = false`). Enabling it in R02 earned 0 reward, suggesting it is unnecessary here.

**Unresolved Alternatives:**
- **Shared whiteboard link (f)** may be required for breakout groups, but this was not tested in R02 (not enabled). The failure in R02 could stem from missing `f` or including `c`, but evidence is insufficient to confirm either.
- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (as in R02), but this was not explicitly tested.

**Excluded Possibilities:**
- **Background music (x)** and **Decorative lights (y)** are never required in this context, as they were not enabled or rewarded in R02.

**Applicability:**
- This rule applies to small in-person meetings with breakout groups and no presentation. For other scenarios (e.g., large meetings, remote attendees), additional testing is required.

## Workflow
1. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: enable device d for remote attendees]
2. Enable device `b` (Door occupancy sign) if `large_meeting = false`
3. Enable device `a` (Main lighting) unconditionally
4. Enable device `e` (Lectern amplification) if `breakout_groups = true`
5. Skip enabling device `c` (Projector) if `presentation = false`
