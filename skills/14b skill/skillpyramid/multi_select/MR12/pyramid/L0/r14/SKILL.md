---
name: multi-select-mr12-r14
description: |
  Provisional Skill for Instance R14
---

### Provisional Skill for Instance R14

**Supported Rules**  
When `presentation = true` and `large_meeting = true`, the required devices are:  
- **a (Main lighting)**  
- **b (Door occupancy sign)**  
- **c (Projector)**  
- **e (Lectern amplification)**  

**Evidence**  
- Trajectory R14: Enabled `a`, `b`, `c`, and `e` for a scenario with `presentation = true`, `large_meeting = true`, and `remote_attendees = false`. Task success confirms this combination was correct.  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `b (Door occupancy sign)` is required for `large_meeting = true` alone (without `presentation`).  
  - Whether `e (Lectern amplification)` is required for `presentation = true` alone (without `large_meeting`).  
- **Excluded possibilities**:  
  - `d (Video conferencing terminal)` is not required when `remote_attendees = false`.  
  - `f (Shared whiteboard link)` is not required here, but its exclusion is not definitively ruled out for `presentation = true` scenarios.  

**Applicability**  
This rule applies to scenarios with both `presentation` and `large_meeting` attributes. Other attributes (`training`, `remote_attendees`, `breakout_groups`) are false in this case and do not override the supported rule.  

**Limitations**  
A single example cannot establish universal requirements. Further testing is needed to confirm whether `a`, `b`, `c`, and `e` are always required for `presentation ∧ large_meeting`, or if other attributes (e.g., `training`) might modify this.
