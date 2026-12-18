---
name: multi-select-mr01-r15
description: |
  Provisional Skill: Device Requirements for Training Sessions with Presentations
---

### Provisional Skill: Device Requirements for Training Sessions with Presentations

**Supported Rules:**
- [reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]
- **Projector (c)** is required when a presentation is planned (`presentation = true`).
- **Shared Whiteboard Link (f)** is required for training sessions (`training = true`) to facilitate interactive content sharing.

**Applicability:**
- These rules apply when:
  - `training = true` (training session),
  - `presentation = true` (presentation planned),
  - `remote_attendees = false` (all in-person),
  - `breakout_groups = false` (group stays together).

**Evidence from Trajectory R15:**
- Enabled devices: `a`, `c`, `e` (correct for lighting, presentation, and training).
- Task failed due to missing `f` (shared whiteboard link), which is implied to be required for training sessions.
- No reward for enabling `f` (not attempted), and the final `ready()` call failed.

**Unresolved Cases:**
- **Alternative Explanation:** The whiteboard link (`f`) might not be required in all training scenarios. However, the failure in R15 suggests its necessity for this specific context.
- **Untested Possibility:** Could `f` be conditionally required only when breakout groups are planned (`breakout_groups = true`)? The evidence here rules out this possibility because `breakout_groups = false` in R15, yet `f` was still required.

**Citation:**
- Trajectory R15: Enabled `a`, `c`, `e` but missed `f`, leading to task failure. This supports the inclusion of `f` for training sessions with presentations.
