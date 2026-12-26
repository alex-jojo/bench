---
name: multi-select-mr04-r04
description: |
  Provisional Skill for Instance R04
---

### Provisional Skill for Instance R04

**Supported Rules:**
- **Video conferencing terminal (d)** is **not required** when **remote_attendees is false**.  
  - Evidence: In this episode, `remote_attendees` was explicitly false (all attendees in-person), and enabling `d` contributed to a failed task (`task_success: false`). While the system initially rewarded enabling `d` (reward: 1), the final outcome confirms it was not part of the correct set. This aligns with the policy that device requirements depend on attributes, not names.  
  - **Excluded possibility**: `d` is required for training sessions.  
  - **Untested possibility**: Other devices (e.g., `b`, `c`, `e`) might be required for breakout groups or training, but this episode does not confirm or rule them out.

**Unresolved Alternatives:**  
- The failure could also stem from missing required devices (e.g., `f` might not be needed, or `a` might be optional). However, the inclusion of `d` (video conferencing) when `remote_attendees` is false is a **tested exclusion** based on this episode.  

**Applicability:**  
- This rule applies to **any training session** with `remote_attendees: false`, regardless of other attributes like `breakout_groups` or `presentation`.  

**Cited Observations:**  
- Trajectory R04: `remote_attendees: false`, `enable_device(d)` rewarded (1 point), but `task_success: false` after enabling `d`.  
- Policy: Device requirements are determined by attributes, not device names.  

**Note:** A single episode cannot establish an "always" rule. Further evidence is needed to confirm `d` is universally excluded when `remote_attendees: false`.
