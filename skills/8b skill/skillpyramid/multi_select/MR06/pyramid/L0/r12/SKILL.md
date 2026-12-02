---
name: multi-select-mr06-r12
description: |
  Skill: Provisional Room Setup Rules for Presentation and Training Sessions
---

### Skill: Provisional Room Setup Rules for Presentation and Training Sessions

**Supported Rules**  
For a booking with `presentation: true`, `training: true`, `large_meeting: false`, `breakout_groups: false`, and `remote_attendees: false`:  
- **Required devices**: `b` (on), `e` (on), `a` (on), `c` (on).  
- **Disabled devices**: `f` (off), `y` (off).  

**Observations**  
- The trajectory confirms that turning `b` and `e` to `on` (from initial `off`) and `f`/`y` to `off` (from initial `on`) achieved a successful setup (`task_success: true`).  
- Devices `a` and `c` were left `on` (initially correct) and not altered, suggesting they are required by default or other unspecified attributes.  

**Unresolved Alternatives**  
- **Untested Possibility**: Could `a` and `c` be required by `presentation` or `training` attributes?  
- **Ruled Out**: The evidence does not support `f` or `y` being required under these conditions.  

**Caveats**  
- This rule applies only to the specific booking attributes in this trajectory.  
- Other configurations (e.g., `large_meeting: true`) may require different device states, which are not addressed here.  

**Cited Evidence**  
- Trajectory `R12`: Adjusted `b`, `e`, `f`, and `y` to match the final on-list `["a", "b", "c", "e"]`.  
- `task_success: true` confirms the target state was achieved.
