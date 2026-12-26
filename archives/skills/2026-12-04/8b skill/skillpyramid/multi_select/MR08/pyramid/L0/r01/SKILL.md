---
name: multi-select-mr08-r01
description: |
  Skill: Breakout Groups Configuration
---

### Skill: Breakout Groups Configuration  
**Rule:** When `breakout_groups` is true, ensure devices **a**, **b**, and **f** are on, and devices **d** and **x** are off. This aligns with the successful trajectory (R01), where these changes achieved `task_success`.  

**Applicability:**  
- **Devices a and b** are always required (confirmed by their persistence in the final on-list).  
- **Device f** is required when `breakout_groups` is true (turned on in R01).  
- **Devices d and x** are explicitly turned off, indicating they are not required for breakout groups.  

**Unresolved Alternatives:**  
- Could other devices (e.g., **c**, **e**, **g**) be conditionally required? The evidence does not address this, so their status remains untested.  
- Could `breakout_groups` interact with other attributes (e.g., `large_meeting`) in different scenarios? This case only involves `breakout_groups` being true, so such interactions are untested.  

**Excluded Possibilities:**  
- The initial state of **d** and **x** being on was corrected, ruling out their necessity for the target configuration.  
- The reward system confirmed that turning **f** on and **d/x** off were correct steps, validating these rules.  

**Limitation:** This rule applies only to the specific booking attributes in R01. Generalization to other scenarios (e.g., with `large_meeting` or `remote_attendees` true) requires further evidence.
