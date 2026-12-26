---
name: multi-select-mr04-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rules**  
- **Breakout groups** (true) and **presentation** (true) likely require **shared whiteboard link** (f) and **projector** (c). These were rewarded when enabled, suggesting they are required for collaborative activities and presentations.  
- **Large_meeting** (true) may necessitate **main lighting** (a) and **lectern amplification** (e) for visibility and audio clarity. These were enabled and contributed to the partial score.  

**Excluded Possibilities**  
- **Video conferencing terminal** (d) and **decorative lights** (y) were enabled but **not rewarded**, implying they are **not required** for this configuration (in-person, no remote attendees, no training).  
- **Door occupancy sign** (b) was enabled but not rewarded, suggesting it is **not required** for large meetings with in-person attendance.  

**Unresolved Alternatives**  
- The failure to achieve `task_success` indicates the correct device set remains ambiguous. The policy may require **additional devices** (e.g., **background music** x or others) not tested here, or the inclusion of **some enabled devices** (e.g., a, e) may be coincidental.  
- The **exact dependency logic** (e.g., whether `presentation` alone mandates `c` and `f`) is not fully validated, as alternative configurations could exist.  

**Citations**  
- Enabled devices `d`, `y`, and `b` earned **0 reward**, ruling them out for this case.  
- Enabled devices `f`, `a`, and `e` earned **1+ rewards**, supporting their inclusion.  
- Final `on-list` included 7 devices, but `task_success` was **false**, indicating a mismatch with the hidden correct set.  

**Applicability**  
This skill applies to **large, in-person meetings with presentations and breakout groups**. It avoids assumptions about device requirements based on names (e.g., `video conferencing` for in-person use) and prioritizes evidence from reward signals. Alternative explanations (e.g., `d` being required for presentation AV) remain unresolved.
