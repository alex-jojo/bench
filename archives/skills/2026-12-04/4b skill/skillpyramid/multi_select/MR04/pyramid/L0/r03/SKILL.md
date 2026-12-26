---
name: multi-select-mr04-r03
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a booking with `large_meeting: true` and `breakout_groups: true`, devices **a** and **b** must be turned on. The `presentation: true` attribute requires device **f** to remain on. Initial devices **e** and **y** are untested but were turned off, suggesting they are not required under these conditions.  

**Supported Rules:**  
- **Always on**: `a` (breakout groups), `f` (presentation).  
- **Never on**: `e`, `y` (initially on but turned off).  
- **Unverified**: Device **c** (not mentioned in steps or initial_on) may require further testing.  

**Excluded Possibilities:**  
- `e` and `y` are not required for the given attributes, as they were turned off.  
- `training: false` and `remote_attendees: false` do not influence device settings in this case.  

**Unresolved Alternatives:**  
- Whether device **c** (not in initial_on or steps) is required for breakout groups or presentation.  
- Whether additional devices (e.g., `d`, `g`) are needed for `large_meeting` but were not tested.  

**Evidence Cited:**  
- Trajectory ID: `R03` (steps 1–5).  
- Final on-list: `["a", "b", "f"]` (matches `large_meeting` and `presentation` requirements).  
- Initial on-list: `["e", "f", "y"]` (e and y turned off, f retained).
