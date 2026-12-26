---
name: multi-select-mr04-r06
description: |
  Provisional Skill for Device Setup
---

### Provisional Skill for Device Setup

**Supported Rules:**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (evidenced in trajectory R06, where remote participation necessitated device `d`).  
- **Projector (c)** is required when `presentation` is true (trajectory R06 included `c` for the planned presentation).  
- **Main lighting (a)** and **door occupancy sign (b)** were enabled in this case but may be context-dependent (e.g., standard for small groups or low-light environments).  

**Applicability:**  
This setup applies to scenarios with `presentation = true` and `remote_attendees = true`, but does not account for `training`, `large_meeting`, or `breakout_groups` (all false in this case).  

**Unresolved Alternatives:**  
- Whether `a` and `b` are universally required for small groups or if their inclusion here was coincidental.  
- Potential interactions between attributes (e.g., `presentation` and `remote_attendees` together might necessitate additional devices not tested here).  

**Citations:**  
- Trajectory R06 confirmed success with devices `d`, `c`, `a`, and `b` under conditions: `presentation = true`, `remote_attendees = true`, `training = false`, `large_meeting = false`, `breakout_groups = false`.  
- No evidence rules out other configurations for similar attributes.
