---
name: multi-select-mr06-r08
description: |
  Provisional Skill for Instance R08 using shared device enablement logic
---

### Provisional Skill for Instance R08

**Supported Rules**  
1. **Remote attendees (remote_attendees = true)** require the **video conferencing terminal (d)**.  
   - Observed in R08: Enabled `d` for remote participation.  

2. **Training session (training = true)** with a **presentation (presentation = true)** requires:  
   - **Projector (c)** for visual content.  
   - **Lectern amplification (e)** for audio support.  
   - Observed in R08: Enabled `c` and `e` for presentation needs.  

3. **Main lighting (a)** and **door occupancy sign (b)** are likely always enabled for standard room readiness, regardless of specific attributes.  
   - Observed in R08: Enabled `a` and `b` as baseline setup.  

**Unresolved Alternatives**  
- **Shared whiteboard link (f)** was not enabled in R08, but its exclusion cannot confirm it is *never* required. Other scenarios (e.g., collaborative training) might necessitate it.  
- **Breakout groups (breakout_groups = false)** in R08 did not trigger additional device requirements, but this does not rule out their relevance in other contexts.  

**Excluded Possibilities**  
- **Decorative lights (y)** and **background music (x)** were not enabled, consistent with a focused training session (no evidence suggests they are required for such events).  

**Applicability**  
This skill applies to training sessions with remote attendees and presentations. It does not address large meetings, breakout groups, or non-training scenarios.  

**Workflow**  
[reuse skill: device-enablement-attributes | when: remote_attendees, presentation, training, large_meeting, breakout_groups | provides: device enablement based on booking attributes]  
- Confirm the shared skill handles:  
  - `remote_attendees` → `d`  
  - `presentation` → `c`  
  - `breakout_groups` → `f`  
  - `large_meeting` → `a` and `b`  
  - `training` → `e`  

**Citations**  
- R08: Enabled `d` (remote), `c`/`e` (presentation), `a`/`b` (baseline). Outcome: `task_success = true`.
