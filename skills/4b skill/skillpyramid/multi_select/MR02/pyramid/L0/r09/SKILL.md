---
name: multi-select-mr02-r09
description: |
  **Provisional Skill: Room Setup for Large Meeting with Presentation**
---

**Provisional Skill: Room Setup for Large Meeting with Presentation**  
The observations establish that when a booking has `presentation: true`, `large_meeting: true`, and `remote_attendees: false`, the following devices must be **on**: `a`, `c`, and `e`. Devices `d` and `x` must be **off**. Device `b` is **always on** regardless of attributes.  

**Supported Rules**:  
- **Always on**: `b` (confirmed by initial and final on-lists).  
- **Required by two attributes (presentation + large_meeting)**: `a`, `c`, `e` (turned on in steps).  
- **Never required**: `d`, `x` (explicitly turned off).  

**Un-tested Possibility**:  
Device `b` might be required by another attribute (e.g., `training` or `breakout_groups`), but the policy’s fixed rules here confirm it is always on, consistent with the initial and final states.  

**Evidence Rules Out**:  
- `d` and `x` are not required for this booking (they were turned off).  
- `a`, `c`, and `e` are not required by any single attribute (e.g., `training` or `remote_attendees`), but their on-state aligns with `presentation` and `large_meeting`.  

**Alternative Explanations**:  
- `b` could be a standard device always on, independent of attributes.  
- `d` and `x` might be unrelated to the booking’s attributes but were turned off per policy.  

**Trajectory ID**: `R09`  
**Key Observations**:  
- `a`, `c`, `e` turned on (rewarded).  
- `d`, `x` turned off (rewarded).  
- `b` remained on (initial and final states).
