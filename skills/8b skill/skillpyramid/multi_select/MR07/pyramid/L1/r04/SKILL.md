---
name: multi-select-mr07-r04
description: |
  Provisional Skill: Device Configuration for Training & Large Meetings with Breakout Groups
---

### Provisional Skill: Device Configuration for Training & Large Meetings with Breakout Groups

**Supported Rules:**  
- **Training + Large Meeting → Devices a and b must be on.**  
  - Evidence: In the successful trajectory (R04), `training` and `large_meeting` were both true. Devices `a` and `b` were explicitly turned on, and the final state included them. This aligns with the policy that devices are required based on combinations of attributes.  

**Breakout Groups Handling:**  
[reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: devices a and b on]  
- This rule ensures devices **a** and **b** are activated when `breakout_groups` is true, as required by multiple booking configurations.  

**Excluded Possibility:**  
- **Device y is not required in this configuration.**  
  - Evidence: Device `y` was initially on but was explicitly turned off during the setup. This indicates it was not part of the target state, possibly due to conflicting attributes or a policy exclusion.  

**Unresolved Alternative:**  
- **Why was device y initially on but excluded?**  
  - The trajectory does not clarify whether `y` was part of the default state or a misconfiguration. While the final state excluded it, this could reflect either a policy rule (e.g., `y` is never required) or a contextual override (e.g., `y` is only needed for presentations, which were false here).  

**Applicability:**  
This skill applies to bookings with `training: true`, `large_meeting: true`, and `breakout_groups: true`. It does not generalize to other attribute combinations (e.g., `training: false`).  

**Citations:**  
- Trajectory R04: `training`, `large_meeting`, and `breakout_groups` were all true, and the final on-list included `a`, `b`, `e`, `f` while excluding `y`.  
- Policy: Devices are required based on attribute combinations, not individual attributes.
