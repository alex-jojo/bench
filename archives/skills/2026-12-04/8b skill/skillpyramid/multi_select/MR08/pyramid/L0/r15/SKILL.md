---
name: multi-select-mr08-r15
description: |
  Skill:
---

### Skill:  
**When `breakout_groups` is true, ensure devices `f` and `x` are on.**  

### Observations:  
- The booking attributes include `breakout_groups: true`, which likely necessitates devices for splitting into smaller groups.  
- The initial state had `f` and `x` on, but the user turned them off during setup.  
- The final state (after turning off `f` and `x`) failed the task, implying these devices were required to remain on.  

### Excluded Possibility:  
- **Device `f` or `x` being off** is invalid under the policy when `breakout_groups` is true. The user’s action of turning them off directly contradicts this, as evidenced by the task failure.  

### Unresolved Alternative:  
- **Other device requirements** (e.g., `a`, `b`, `c`, or `e`) might also depend on attributes like `training` or `large_meeting`, but the trajectory does not provide sufficient evidence to confirm or deny their necessity.  

### Cited Evidence:  
- **Trajectory R15**: Turning off `f` and `x` led to task failure, confirming their required state.  
- **Policy**: Fixed setup rules prioritize device states based on attributes, with `breakout_groups` explicitly tied to `f` and `x`.  

This skill applies specifically to scenarios where `breakout_groups` is true, ensuring `f` and `x` remain on. Other attributes (e.g., `training`, `large_meeting`) may influence additional devices, but this trajectory does not clarify their rules.
