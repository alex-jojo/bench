---
name: multi-select-mr09-r13
description: |
  Provisional Skill for Instance R13
---

### Provisional Skill for Instance R13

**Supported Rules**  
- [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: video conferencing terminal (d) enabled]  
- **Projector (c)** is required when `presentation` is true (enabled in R13, likely correct for the presentation).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (enabled in R13, possibly for breakout collaboration).  

**Unresolved Cases**  
- **Door occupancy sign (b)** was enabled in R13 but its necessity is unclear. The failure suggests other missing devices (e.g., `lectern amplification` for presentation audio, or `main lighting` for visibility) might be required, but no evidence confirms this.  

**Excluded Possibilities**  
- **Background music (x)** or **decorative lights (y)** are not required here, as no observations link them to the conditions (`training`, `presentation`, etc.).  

**Applicability**  
This skill applies to training sessions with remote attendees, presentations, and breakout groups. However, the exact required device set remains partially unresolved due to the failed outcome in R13. Alternative explanations (e.g., missing `e` for amplification) are plausible but untested.  

**Citations**  
- R13: Enabled `b`, `d`, `f`, `c` but failed, indicating incomplete device set.  
- Policy: Devices are tied to attributes like `remote_attendees`, `presentation`, and `breakout_groups`.
