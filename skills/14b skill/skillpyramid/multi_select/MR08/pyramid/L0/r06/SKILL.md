---
name: multi-select-mr08-r06
description: |
  Provisional Skill: Device Configuration for Training Sessions with Breakout Groups
---

### Provisional Skill: Device Configuration for Training Sessions with Breakout Groups

**Supported Rules (Established by Observations):**  
1. **Training Session Requirements**:  
   - **`e` (Lectern amplification)** and **`c` (Projector)** are likely required for training sessions (`training = true`).  
     - *Evidence*: Enabled in this episode (`reward = 1` for `e`, `c` was enabled but only earned `reward = 0`—possibly due to being a baseline device).  
   - **`f` (Shared whiteboard link)** is required when breakout groups are planned (`breakout_groups = true`).  
     - *Evidence*: Enabled in this episode (`reward = 1`).  

2. **Large Meeting Adjustments**:  
   - **`b` (Door occupancy sign)** is required for large meetings (`large_meeting = true`).  
     - *Evidence*: Enabled in this episode (`reward = 1`).  

3. **In-Person Attendance**:  
   - **`d` (Video conferencing terminal)** is **not required** when `remote_attendees = false`.  
     - *Evidence*: Enabled in this episode but **not confirmed** as required (task failed, suggesting `d` may have been unnecessary).  

4. **Baseline Lighting**:  
   - **`a` (Main lighting)** is always required.  
     - *Evidence*: Enabled early (`reward = 1`).  

**Untested Possibilities**:  
- **`x` (Background music)**: Its inclusion in this episode (`enabled, reward = 0`) is unresolved. No policy explicitly links it to the observed attributes (`presentation = false`, `remote_attendees = false`).  

**Excluded Possibilities**:  
- **`d` (Video conferencing terminal)** is **not required** when `remote_attendees = false` (evidence from task failure).  
- **`x` (Background music)** is **not required** for training sessions with breakout groups (no reward or confirmation).  

**Unresolved Cases**:  
- The role of **`f` (Shared whiteboard link)** in breakout groups is supported here, but its necessity in other contexts (e.g., without breakout groups) remains untested.  
- The inclusion of **`b` (Door occupancy sign)** for large meetings may depend on venue-specific policies not fully captured here.  

**Citations**:  
- Trajectory `R06`: Enabled devices `e`, `a`, `c`, `d`, `x`, `f`, `b`; task failed (`task_success = false`).  
- Rewards: `e` (1), `a` (1), `d` (1), `f` (1), `b` (1) suggest partial alignment with policy, but final list was invalid.  

**Applicability**:  
This skill applies to training sessions (`training = true`) with breakout groups (`breakout_groups = true`) and large in-person groups (`large_meeting = true`, `remote_attendees = false`). Alternative explanations (e.g., `d` being required for other reasons) remain possible but unconfirmed.
