---
name: multi-select-mr06-r01
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations
---

### Provisional Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations

**Supported Rules:**
- **Projector (c):** Required when `presentation` is true (confirmed by trajectory R01, where enabling `c` earned a reward).
- **Video conferencing terminal (d):** Required when `remote_attendees` is true (confirmed by trajectory R01, where enabling `d` earned a reward).
- **Main lighting (a):** Required for large meetings (`large_meeting` is true) to ensure visibility for both in-person and remote attendees (supported by trajectory R01, where `a` was enabled and the setup succeeded).
- **Door occupancy sign (b):** Enabled in this case, but its necessity is **untested**. While `large_meeting` and `remote_attendees` may justify it (e.g., signaling room usage), no other evidence confirms this as a general rule. It could be an alternative explanation for the setup.

**Excluded Possibilities:**
- **Shared whiteboard link (f):** Not required here, as `training` is false and `breakout_groups` is false (trajectory R01 did not enable `f`).

**Unresolved Alternatives:**
- The role of `door occupancy sign (b)` remains ambiguous. While it was included in the successful setup, its inclusion may depend on venue-specific policies not explicitly tied to the given attributes. This does not contradict the evidence but cannot be generalized without further data.

**Applicability:**  
This rule applies to scenarios where `large_meeting`, `remote_attendees`, and `presentation` are true, and `training` and `breakout_groups` are false. However, the inclusion of `b` remains an open question.
