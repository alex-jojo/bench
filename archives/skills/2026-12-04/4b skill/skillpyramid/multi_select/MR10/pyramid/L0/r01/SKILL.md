---
name: multi-select-mr10-r01
description: |
  **Skill Output:**
---

**Skill Output:**  
When `breakout_groups` is true, devices **a** and **b** must be on, while **d** and **x** must be off. This is supported by the trajectory where `breakout_groups` was true, and the final state after steps was `["a", "b"]` (with `d` and `x` turned off).  

- **Rules established:**  
  - `breakout_groups: true` → **a** and **b** are on (confirmed by the final on-list).  
  - `breakout_groups: true` → **d** and **x** are off (confirmed by their explicit deactivation in the steps).  

- **Rules excluded:**  
  - **d** and **x** are not required to be on when `breakout_groups` is true (evidence from the trajectory explicitly turns them off).  

- **Unresolved alternatives:**  
  - The policy may allow other devices (e.g., **c**) to be on or off in cases where `breakout_groups` is true, but this trajectory does not test such scenarios.  
  - The role of `training`, `presentation`, or `large_meeting` attributes in this setup is not explicitly determined by the trajectory.  

**Trajectory ID:** R01  
**Key observations:**  
- The final on-list `["a", "b"]` matches the target state after deactivating `d` and `x`.  
- The successful `ready()` call confirms the final state aligns with the policy for `breakout_groups: true`.
