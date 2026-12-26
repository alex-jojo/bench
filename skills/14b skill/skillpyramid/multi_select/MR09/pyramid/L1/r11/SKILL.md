---
name: multi-select-mr09-r11
description: |
  Provisional Skill for Instance R11 with reused video conferencing logic
---

### Provisional Skill for Instance R11

**Supported Rules**  
1. **Video Conferencing Terminal (d)** is required when `remote_attendees` is true (observed reward +1 in step 5).  
2. **Projector (c)** is required when `presentation` is true (reward +1 in step 2).  
3. **Main Lighting (a)** is always required (reward +1 in step 1).  
4. **Lectern Amplification (e)** is required when `presentation` is true (no reward, but included in successful steps).  
5. **Door Occupancy Sign (b)** is required when `large_meeting` is true (reward +1 in step 6).  

**Excluded Possibilities**  
- **Decorative Lights (y)** are not required (reward 0 in step 3).  
- **Shared Whiteboard Link (f)** is not required in this case (not enabled, and no reward).  

**Unresolved Alternatives**  
- The necessity of **Lectern Amplification (e)** for `presentation` is not definitively proven (no reward, but included).  
- Whether **Door Occupancy Sign (b)** is required for `large_meeting` could depend on other attributes (e.g., `breakout_groups`).  

**Cited Evidence**  
- Rewards for `d` (step 5), `c` (step 2), `a` (step 1), and `b` (step 6) confirm their inclusion.  
- Task failure suggests missing or extra devices (e.g., `f` untested, `y` excluded).  

**Applicability**  
This skill applies to scenarios with `presentation=true`, `remote_attendees=true`, `large_meeting=true`, and `breakout_groups=false`. Alternative explanations (e.g., `f` for presentations) remain untested.

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")`  
2. If `presentation` is true, enable device `c` (Projector) using `enable_device("c")`  
3. If `presentation` is true, enable device `e` (Lectern amplification) using `enable_device("e")`  
4. If `large_meeting` is true, enable device `b` (Door occupancy sign) using `enable_device("b")`  
5. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees: true | provides: enables device d for remote attendees]
