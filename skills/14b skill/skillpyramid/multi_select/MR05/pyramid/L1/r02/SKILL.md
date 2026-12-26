---
name: multi-select-mr05-r02
description: |
  Provisional Skill for Device Configuration with Reused Core Lighting
---

### Provisional Skill for Device Configuration

**Supported Rules (Established by Trajectory R02):**  
- [reuse skill: enable-main-lighting-and-door-occupancy-for-large-meetings | when: large_meeting=true | provides: core lighting and occupancy devices]  
- **Projector (c)** is required when `presentation = true`.  

**Applicability:**  
These rules apply to scenarios with:  
- `large_meeting = true` (large group size),  
- `presentation = true` (planned presentation),  
- `remote_attendees = false` (all in-person),  
- `training = false` (no training session),  
- `breakout_groups = false` (no group splitting).  

**Unresolved Alternatives:**  
- The necessity of **Shared whiteboard link (f)** or **Lectern amplification (e)** is not confirmed; their absence here may be coincidental or due to untested conditions.  

**Evidence:**  
- Trajectory R02 successfully enabled `c` under the given conditions (`large_meeting = true`, `presentation = true`, `remote_attendees = false`).  
- The core lighting and occupancy devices (`a`, `b`) are now managed by the reused skill, which has been validated across 11 distinct episodes.  

**Untested Possibilities:**  
- Whether additional devices (e.g., `f` for collaboration) are required when `breakout_groups = true`.  

**Note:** This rule does not generalize beyond the observed attributes. A single example cannot confirm "always" or "never" requirements.
