---
name: multi-select-mr04-r14
description: |
  Provisional Skill for Instance R14
---

### Provisional Skill for Instance R14

**Supported Rules**  
- **Enable Main lighting (a)** when `large_meeting` is true.  
- **Enable Door occupancy sign (b)** when `large_meeting` is true.  
- **Enable Lectern amplification (e)** when `breakout_groups` is true.  
- **Enable Shared whiteboard link (f)** when `breakout_groups` is true.  

**Observations**  
- The successful episode (R14) enabled devices **a, b, e, f** under conditions:  
  - `large_meeting = true` (explicit in the request).  
  - `breakout_groups = true` (explicit in the request).  
  - Other attributes (`presentation = false`, `remote_attendees = false`, `training = false`) were not linked to any device in this case.  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `large_meeting` alone (without `breakout_groups`) requires devices **a** and **b**.  
  - Whether `breakout_groups` alone (without `large_meeting`) requires devices **e** and **f**.  
- **Ruled-out cases**:  
  - Devices **c** (Projector) and **d** (Video conferencing terminal) were not enabled, consistent with `presentation = false` and `remote_attendees = false`.  

**Limitations**  
- A single example cannot confirm that these rules apply universally. Other scenarios may involve different combinations of attributes or device requirements.  

**Citations**  
- Trajectory R14: Enabled **a, b, e, f** under `large_meeting = true` and `breakout_groups = true`.  
- No other historical records are provided for comparison.
