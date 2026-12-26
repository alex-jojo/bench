---
name: multi-select-mr01-r09
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules (Evidence-Based):**  
- **When `presentation` is true and `large_meeting` is true**, devices **a, b, c, e** must be **on**.  
- **When `presentation` is true**, devices **d and x** must be **off** (observed in this case, but not confirmed as a universal rule).  

**Applicability:**  
This configuration aligns with the booking attributes in this episode:  
- `presentation: true`  
- `large_meeting: true`  
- `remote_attendees: false` (no remote-specific devices needed)  
- `training: false` (no training-specific adjustments)  
- `breakout_groups: false` (no breakout-specific devices required)  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Whether `device c` is required for `large_meeting` alone (without `presentation`).  
  - Whether `device e` is tied to `presentation` or another attribute.  
- **Excluded possibilities:**  
  - **`device d` and `x` being required** for `presentation` (evidence shows they were turned off here, but this is not a definitive rule).  

**Citations:**  
- Trajectory R09: Final on-list `["a", "b", "c", "e"]` confirmed task success with `presentation: true` and `large_meeting: true`.  
- Initial state `["b", "d", "x"]` was modified to exclude `d` and `x`, suggesting they are not needed for this setup.  

**Note:** This skill is provisional. Further episodes with varying attributes (e.g., `presentation: true` + `breakout_groups: true`) are needed to confirm or refine these rules.
