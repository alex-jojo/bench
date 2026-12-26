---
name: multi-select-mr12-r04
description: |
  Provisional Skill for Instance R04
---

### Provisional Skill for Instance R04

**Supported Rules**  
1. **Main lighting (a)** is required for all bookings (always on).  
2. **Door occupancy sign (b)** is required when `large_meeting = true`.  
3. **Video conferencing terminal (d)** is required when `remote_attendees = true`.  
4. **Lectern amplification (e)** is required when `training = true`.  

**Observations**  
- The successful episode (R04) enabled devices `a`, `b`, `d`, and `e` for a request with:  
  - `large_meeting = true` (triggering `b`),  
  - `remote_attendees = true` (triggering `d`),  
  - `training = true` (triggering `e`),  
  - `presentation = false` (excluding projector `c`),  
  - `breakout_groups = false` (excluding devices for group splitting).  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `a` (Main lighting) is always required, even for non-training or non-large meetings (no counterexamples here).  
  - Whether `f` (Shared whiteboard link) is required for training sessions (not enabled here, but not explicitly excluded).  
- **Ruled-out cases**:  
  - `c` (Projector) is not required when `presentation = false` (confirmed by exclusion in this episode).  
  - `x` (Background music) and `y` (Decorative lights) are not required for training sessions (not enabled here, but no explicit policy).  

**Applicability**  
This skill applies to training sessions with remote attendees and large groups. Other scenarios (e.g., small meetings, no training, or no remote attendees) may require different device configurations.  

**Citations**  
- Trajectory R04: Enabled `a`, `b`, `d`, `e` for `training = true`, `remote_attendees = true`, `large_meeting = true`.  
- Outcome: Task success with no extra or missing devices.
