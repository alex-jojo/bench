---
name: multi-select-mr11-r17
description: |
  Provisional Skill for Instance R17
---

### Provisional Skill for Instance R17

**Supported Rules:**
- **Enable Main Lighting (a)**: Rewarded when enabled (step 1), suggesting it is required for large meetings.  
- **Enable Projector (c)**: Rewarded when enabled (step 2), likely required for presentations (`presentation = true`).  
- **Enable Door Occupancy Sign (b)**: Rewarded when enabled (step 5), possibly required for large groups (`large_meeting = true`).  
- **Enable Lectern Amplification (e)**: Rewarded when enabled (step 6), likely required for presentations (`presentation = true`).  

**Excluded Devices:**  
- **Video Conferencing Terminal (d)**: Enabled but not rewarded (step 4), and `remote_attendees = false` rules out its necessity.  
- **Shared Whiteboard Link (f)**: Enabled but not rewarded (step 3), and no attribute (e.g., breakout_groups or training) justifies its use.  

**Unresolved Alternatives:**  
- **Main Lighting (a)**: While rewarded, its necessity for large meetings is not definitively confirmed by the policy. The failure may stem from including extraneous devices (d, f) rather than missing a.  
- **Breakout Groups (f)**: Not required here (`breakout_groups = false`), but the policy does not explicitly link f to this attribute.  

**Observations:**  
- The episode failed due to including **d** (video conferencing) and **f** (whiteboard), which were not rewarded.  
- The correct set likely includes **a, b, c, e** but excludes **d, f**.  

**Citations:**  
- Step 1 (a: reward 1), Step 2 (c: reward 1), Step 5 (b: reward 1), Step 6 (e: reward 1).  
- Outcome: `task_success = false` with on-list `["a","b","c","d","e","f"]`.  

**Conclusion:**  
For large meetings with presentations (`large_meeting = true`, `presentation = true`), enable **a, b, c, e**. Avoid **d, f** when `remote_attendees = false` and `breakout_groups = false`.
