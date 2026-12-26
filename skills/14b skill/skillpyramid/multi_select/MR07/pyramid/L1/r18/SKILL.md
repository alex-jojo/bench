---
name: multi-select-mr07-r18
description: |
  Provisional Skill for Device Configuration
---

### Provisional Skill for Device Configuration

**Supported Rules:**  
- [reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]  
- **Door occupancy sign (b)** is required when `large_meeting` is true (observed in R18).  
- **Projector (c)** is required when `presentation` is true (observed in R18).  
- **Lectern amplification (e)** is required when `training` is true (observed in R18).  

**Applicability:**  
These rules apply to the conditions in R18: `large_meeting=true`, `training=true`, `presentation=true`, `remote_attendees=false`, `breakout_groups=false`.  

**Unresolved Alternatives:**  
- **Device `b` (Door occupancy sign):** Could be required for any `large_meeting` (tested here) or only when combined with `training` (untested).  
- **Device `a` (Main lighting):** Delegated to `enable-main-lighting-on-room-ready` as a foundational requirement.  
- **Devices `d` (Video conferencing), `f` (Shared whiteboard), `x`, `y`:** Excluded here due to `remote_attendees=false` and `breakout_groups=false`, but no evidence rules out their use in other configurations.  

**Evidence:**  
- R18 confirmed success with `a, b, c, e` enabled under the above conditions.  
- No other episodes provided to test alternative attribute combinations.  

**Note:** A single example cannot establish universal rules. These observations are provisional and require further validation.
