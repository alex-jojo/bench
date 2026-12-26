---
name: multi-select-mr08-r18
description: |
  Provisional Skill: Training Setup with Remote Attendance
---

### Provisional Skill: Training Setup with Remote Attendance

**Supported Rules:**
- **Enable Main lighting (a)**: Required for any session, regardless of attributes (observed in all steps).
- **Enable Video conferencing terminal (d)**: Required when `remote_attendees` is true (confirmed in this case).
- **Enable Lectern amplification (e)**: Required when `presentation` is true (linked to the presentation in the request).
- **Enable Projector (c)**: Required for training sessions with presentations (observed here).
- **Enable Door occupancy sign (b)**: Required when `large_meeting` is true (correlates with the "large group" description).

**Applicability:**
This setup applies when:
- `training` is true (confirmed here).
- `remote_attendees` is true (confirmed here).
- `presentation` is true (confirmed here).
- `large_meeting` is true (confirmed here).
- `breakout_groups` is false (confirmed here, as attendees stay together).

**Unresolved Alternatives:**
- **Shared whiteboard link (f)**: Not enabled here, but its exclusion is untested. It may be required in scenarios with breakout groups (not present here) or other untested configurations.
- **Background music (x)** or **Decorative lights (y)**: Not addressed in this episode; their relevance is unknown.
- **Door occupancy sign (b)**: Its necessity for `large_meeting` is inferred but not explicitly validated in this case.

**Evidence:**
- Trajectory **R18** confirms success with devices **a, b, c, d, e** enabled under the described conditions.
- No reward was given for redundant or incorrect enables, confirming the final list matched the required set.

**Note:** A single example cannot establish universal rules. For instance, `large_meeting` might not always require `b`, and `presentation` might not always require `c` or `e`. Further data is needed to generalize.
