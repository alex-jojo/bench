---
name: multi-select-mr05-r09
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules**  
- **Device `a`** should be turned **on** when `presentation` is **true** (observed in trajectory R09, where `presentation: true` and `a` was activated).  
- **Device `c`** should be turned **on** when `large_meeting` is **true** (observed in R09, where `large_meeting: true` and `c` was activated).  
- **Device `b`** should remain **on** regardless of attributes (observed in R09, where `b` was already on and left unchanged).  
- **Devices `d` and `x`** should be turned **off** when `remote_attendees` is **false** and `breakout_groups` is **false** (observed in R09, where `remote_attendees: false` and `breakout_groups: false` led to `d` and `x` being deactivated).  

**Applicability**  
These rules apply to the observed conditions in R09: `presentation: true`, `large_meeting: true`, `remote_attendees: false`, `breakout_groups: false`. The setup succeeded by aligning device states with these attributes.  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `device c` is also required for `training: true` (not tested here).  
  - Whether `device b` is always on or depends on other attributes (e.g., `training` or `breakout_groups`).  
- **Excluded possibilities**:  
  - `Devices d` and `x` are not required when `remote_attendees: false` and `breakout_groups: false` (confirmed by R09).  
  - `Device a` is not required when `presentation: false` (not tested here).  

**Evidence**  
- R09: `presentation: true` → `a` on; `large_meeting: true` → `c` on; `remote_attendees: false` → `d` and `x` off.  
- Final state: `a`, `b`, `c` on (task_success: true).  

**Note**: A single example cannot establish universal rules. These observations are provisional and require validation across additional episodes.
