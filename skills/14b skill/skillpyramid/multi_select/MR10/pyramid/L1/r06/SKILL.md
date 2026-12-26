---
name: multi-select-mr10-r06
description: |
  Provisional Skill for Device Selection with Reuse
---

### Provisional Skill for Device Selection with Reuse

**Supported Rules:**
- **Enable Main lighting (a), Door occupancy sign (b), and Projector (c)** when:
  - `large_meeting` is **true** (confirmed by "We're a large group").
  - `presentation` is **true** (confirmed by "We'll have a presentation").
  - `remote_attendees` is **false** (confirmed by "Everyone will attend in person").
  - `training` is **false** (confirmed by "no training session").
  - `breakout_groups` is **false** (confirmed by "stay together as one group").

**Observations:**
- Trajectory **R06** successfully enabled devices **a**, **b**, and **c** under the above conditions, achieving `task_success: true`.
- The reward sequence (1 for each of the three enables) confirms these were recognized as required devices for the scenario.

**Unresolved Alternatives:**
- **Untested possibilities**: 
  - Whether **Decorative lights (y)** or **Background music (x)** might be required for large meetings (not ruled out by this data).
  - Whether **Shared whiteboard link (f)** is ever required for large meetings with presentations (not triggered here, but no evidence to exclude it).
- **Excluded possibilities**:
  - **Video conferencing terminal (d)** is not required when `remote_attendees` is false (confirmed by this case).
  - **Lectern amplification (e)** is not required here, but this does not rule out its use in other scenarios (e.g., with presentations requiring audio support).

**Applicability:**
- This rule applies to **large meetings with in-person attendance, presentations, and no breakout groups**. 
- **Do not assume** other attributes (e.g., `training`) are irrelevant—additional evidence is needed to generalize. 

**Caveat:**
- A single episode cannot establish universal rules. This skill is provisional and must be validated against other trajectories.

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")`
2. Enable device `b` (Door occupancy sign) using `enable_device("b")`
3. Enable device `c` (Projector) using `enable_device("c")`
4. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees is true | provides: enables video conferencing terminal (d)]
