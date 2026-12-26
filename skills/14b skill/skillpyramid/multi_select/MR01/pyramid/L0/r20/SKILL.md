---
name: multi-select-mr01-r20
description: |
  Provisional Skill for Instance R20
---

### Provisional Skill for Instance R20

**Supported Rules:**
- **Enable Main lighting (a), Projector (c), Door occupancy sign (b), and Video conferencing terminal (d)** when:
  - `presentation = true` (explicitly mentioned in the request).
  - `remote_attendees = true` (some people join remotely).
  - `training = false` (no training session).
  - `large_meeting = false` (small group).
  - `breakout_groups = false` (group stays together).

**Applicability:**
- The trajectory confirms that these four devices were enabled in a successful episode under the above conditions. The reward of 1 for each device suggests they were required for the task success.

**Unresolved Alternatives:**
- **Untested possibilities:** Whether `Door occupancy sign (b)` is required for all small-group meetings or only when remote attendees are present. The evidence does not rule out other configurations (e.g., omitting `b` if the room’s occupancy status is already known).
- **Excluded possibilities:** The trajectory rules out the necessity of `Shared whiteboard link (f)` or `Background music (x)` in this scenario, as they were not enabled and the task succeeded without them.

**Caveats:**
- This example does not establish that these devices are **always** required for `presentation = true` and `remote_attendees = true`. Other attributes (e.g., `large_meeting = true`) might alter the device requirements.
- The policy may tie device requirements to combinations of attributes beyond the ones tested here.
