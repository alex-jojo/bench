---
name: multi-select-mr07-r01
description: |
  Provisional Skill for Instance R01 with lighting reuse
---

### Provisional Skill for Instance R01

**Supported Rules:**
- [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]
- **Door occupancy sign (b)** is required for small groups (large_meeting = false) (rewarded in Step 3).
- **Shared whiteboard link (f)** is required when breakout_groups is true (rewarded in Step 5).

**Unresolved Alternatives:**
- The inclusion of **Projector (c)** and **Lectern amplification (e)** remains untested, as their enablement earned 0 reward. Their necessity is not confirmed in this case.
- The failure to complete the task (task_success = false) suggests at least one device was either missing or incorrectly included, but the exact cause is unresolved due to limited evidence.

**Excluded Possibilities:**
- **Video conferencing terminal (d)** is not required when remote_attendees = false (all in-person), as no reward was given for enabling it here.
- **Background music (x)** and **Decorative lights (y)** are not required in this context, as they were never enabled and no reward was observed for similar devices.

**Applicability:**
- This skill applies to small in-person meetings with breakout groups (large_meeting = false, remote_attendees = false, breakout_groups = true). It does not address training sessions, presentations, or large groups.
