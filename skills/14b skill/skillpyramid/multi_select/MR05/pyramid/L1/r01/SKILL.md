---
name: multi-select-mr05-r01
description: |
  Provisional Skill for Device Selection with Reuse
---

### Provisional Skill for Device Selection with Reuse

**Supported Rules:**
- [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: Enable Main lighting (a) and Door occupancy sign (b)]
- **Exclude "Video conferencing terminal" (d)** and **"Background music" (x)** when `remote_attendees` is false and `large_meeting` is true.  
  *Evidence:* Enabling these devices (steps 3 and 2, respectively) earned 0 points, and their inclusion in the final on-list caused task failure.  

**Unresolved Alternatives:**  
- Whether `breakout_groups` or other attributes (e.g., `presentation`, `training`) influence device requirements is not tested in this episode.  
- The role of "Shared whiteboard link" (f) or "Lectern amplification" (e) remains unexplored here.  

**Applicability:**  
This skill applies to large in-person meetings without training or presentations. It does not address scenarios with remote attendees, breakout groups, or training sessions.  

**Cited Trajectory:**  
- **R01** (initial request: large group, in-person, no training/presentation, breakout groups).  
- Observations: Reuse reference ensures `a` and `b` are rewarded, while `d` and `x` are excluded from the correct final list.  

**Note:** A single episode cannot establish universal rules. Alternative explanations (e.g., `breakout_groups` requiring additional devices) remain possible but untested here.
