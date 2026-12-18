---
name: multi-select-mr09-r16
description: |
  Skill: Provisional Device Setup for Training with Remote Attendees and Breakout Groups (reuses foundational large-meeting devices)
---

### Skill: Provisional Device Setup for Training with Remote Attendees and Breakout Groups

**Supported Rules:**  
1. **[reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]**  
   - Enables **Main lighting (a)** and **Door occupancy sign (b)** as foundational devices for large meetings (per policy).  
2. **Video Conferencing Terminal (d)** is required when `remote_attendees` is true (confirmed by trajectory R16, where enabling `d` earned a reward).  
3. **Shared Whiteboard Link (f)** is required when `breakout_groups` is true (enabled in R16, aligning with collaboration needs for split groups).  

**Applicability:**  
These rules apply to **training sessions** with `remote_attendees = true`, `breakout_groups = true`, and `large_meeting = true`. The combination of these attributes in R16 (e.g., "split into breakout groups" and "some join remotely") directly justified the enabled devices.  

**Unresolved Alternatives:**  
- **Lighting (a):** While enabled in R16, no explicit attribute links it to `training` or `breakout_groups`. It may be a default requirement for all meetings, but this is untested.  
- **Door Occupancy Sign (b):** Its necessity for `remote_attendees = true` is inferred but not explicitly stated in the policy. Other scenarios (e.g., small in-person meetings) might require it or not.  

**Evidence Cited:**  
- Trajectory R16’s successful final on-list (`a`, `b`, `d`, `f`) confirms these devices are required under the given conditions.  
- Rewards for enabling `d` and `f` align with their attributes (`remote_attendees` and `breakout_groups`).  
- No evidence rules out alternative configurations (e.g., omitting `b` in other contexts).  

**Limitations:**  
This skill is provisional and applies only to the specific conditions in R16. A single example cannot establish universal rules (e.g., lighting may be optional in other training scenarios).
