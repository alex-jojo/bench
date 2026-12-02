---
name: multi-select-mr09-r01
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When `breakout_groups` is true, devices `a` and `b` must be on, while devices `d` and `x` must be off.**  

---

### Supported Rules:  
1. **`breakout_groups` → `a` on**:  
   - The booking has `breakout_groups: true`, and the final on-list includes `a`.  
   - The trajectory explicitly turned `a` on (initially off) and earned a reward, confirming it is required.  

2. **`breakout_groups` → `b` on**:  
   - `b` was already on initially and remained on in the final state.  
   - No evidence rules it out; its presence aligns with the target state.  

3. **`breakout_groups` → `d` and `x` off**:  
   - `d` and `x` were initially on but turned off in the final state.  
   - The trajectory earned rewards for turning them off, indicating they are not required.  

---

### Unresolved Alternatives:  
- **Untested possibility**: Could `d` or `x` be required in other scenarios (e.g., if `large_meeting` or `training` were true)?  
  - The trajectory does not test this, as the booking had `large_meeting: false` and `training: false`.  

- **Alternative explanation**:  
  - The policy might require `a` and `b` for breakout groups, but the trajectory does not rule out other devices (e.g., `c`) being required in different contexts.  

---

### Cited Evidence:  
- **Trajectory ID**: `R01`  
  - Final on-list: `["a", "b"]` (after turning `d` and `x` off).  
  - Rewards for setting `a` on and `d/x` off confirm their required states.  
  - `ready()` called successfully, validating the target state.  

This skill is provisional, as the policy may depend on interactions between multiple attributes (e.g., `breakout_groups` and `large_meeting`), which are not tested here.
