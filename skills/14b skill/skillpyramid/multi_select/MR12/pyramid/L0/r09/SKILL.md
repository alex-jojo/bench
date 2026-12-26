---
name: multi-select-mr12-r09
description: |
  Provisional Skill for Instance R09
---

### Provisional Skill for Instance R09

**Supported Rules**  
- **Enable Main lighting (a)** when `training=true` (required for visibility in training sessions).  
- **Enable Door occupancy sign (b)** when `large_meeting=true` (indicates room occupancy for large groups).  
- **Enable Projector (c)** when `presentation=true` (required for presentations).  
- **Enable Lectern amplification (e)** when `training=true` (supports speaker audio in training).  

**Excluded Possibilities**  
- **Video conferencing terminal (d)** is **not required** when `remote_attendees=false` (confirmed by reward=0 for enabling d).  
- **Background music (x)** is **not required** in this context (reward=0 for enabling x).  

**Unresolved Cases**  
- The evidence does not confirm whether `shared whiteboard link (f)` or `decorative lights (y)` are required here.  
- No data confirms if `breakout_groups=false` affects device requirements (e.g., no need for additional screens).  

**Observations from R09**  
- Enabling **a, b, c, e** earned rewards (cumulative 4 points), but including **d** and **x** caused task failure (`task_success=false`).  
- The final on-list included **d** and **x**, which were not required under these conditions.  

**Applicability**  
This rule applies to training sessions with `presentation=true`, `large_meeting=true`, and `remote_attendees=false`. Alternative explanations (e.g., venue-specific overrides) are preserved.
