---
name: multi-select-mr11-r15
description: |
  **Provisional Skill: Setup for Large Meeting with Breakout Groups**
---

**Provisional Skill: Setup for Large Meeting with Breakout Groups**  
The observations establish that for a large meeting with breakout groups (booking attributes: `large_meeting: true`, `breakout_groups: true`), the following rules apply:  
- **Devices `a` and `b` must be on** to support breakout group activities.  
- **Devices `d` and `f` must be on** to accommodate the large meeting setup.  
- **Device `x` must be off** (as it was turned off in the trajectory).  

**Tested Possibility**: The trajectory turned off `d` and `f` (initially on), which contradicts the need for large meeting equipment. This action likely violated the policy, leading to a `task_success: false`.  

**Untested Possibility**: The policy might require **device `x` to be on** for large meetings, but the trajectory turned it off, leaving this unverified.  

**Alternative Explanations**:  
- The initial on-list (`d`, `f`, `x`) may have been for a different booking, and the current setup requires overriding it.  
- `a` and `b` could be for breakout groups, but `d` and `f` might be for large meeting infrastructure (e.g., projectors, screens), which were incorrectly turned off.  

**Unresolved Cases**:  
- The role of `x` in the setup is unclear. The trajectory turned it off, but the policy does not specify its requirements.  
- Whether `a` and `b` are exclusively for breakout groups or could be used for other purposes (e.g., large meeting tech) remains ambiguous.  

**Evidence Cited**:  
- Trajectory ID `R15` shows `a` and `b` were turned on (rewarded), but `d` and `f` were turned off (unrewarded).  
- The final on-list (`a`, `b`) failed to include `d` and `f`, leading to `task_success: false`.
