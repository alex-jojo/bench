---
name: multi-select-mr10-r05
description: |
  Skill Output
---

### Skill Output

**Provisional Skill:**  
When `breakout_groups` is true and `remote_attendees` is true, devices **d** and **f** should be turned on, and device **c** should be turned off. This is supported by the trajectory where, under these conditions, device **c** was turned off (from initial on to off) and devices **d** and **f** were turned on, leading to a successful task.  

**Evidence for Rules:**  
- **Included Rule:**  
  - **Device d** is on in the final state when `breakout_groups` and `remote_attendees` are true. This aligns with the trajectory’s step where device **d** was turned on (rewarded).  
  - **Device f** is on in the final state under the same conditions, consistent with the step where it was turned on.  
  - **Device c** is off in the final state, ruling out its necessity under these attributes.  

- **Excluded Rule:**  
  - Device **c** is not required when `breakout_groups` is true, as it was explicitly turned off in the trajectory. This rules out the possibility that **c** is always needed for breakout groups.  

**Unresolved Alternatives:**  
- The role of devices **a** and **b** in the final on-list (a, b, d, f) is not explicitly tied to the attributes. They may be required for general room setup, but their inclusion is not directly explained by the given attributes.  
- The policy’s exact mapping of `large_meeting` (true) to device requirements is not clarified in this trajectory.  

**Applicability:**  
This skill applies to cases where `breakout_groups` and `remote_attendees` are true, but it does not generalize to other attributes (e.g., `large_meeting` or `training`) not explicitly tested here.  

**Trajectory ID:**  
`R05` (steps 1–4).
