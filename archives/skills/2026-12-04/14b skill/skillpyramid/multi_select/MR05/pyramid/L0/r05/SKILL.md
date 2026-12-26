---
name: multi-select-mr05-r05
description: |
  Skill: Breakout Group Device Configuration
---

### Skill: Breakout Group Device Configuration

**Supported Rules:**  
- When `breakout_groups` is **true**, devices **d** and **f** must be **on**, and device **c** must be **off**.  
  - *Evidence:* In trajectory **R05**, `breakout_groups` was true, and the successful setup required turning off **c** and turning on **d** and **f**.  

**Applicability:**  
- This rule applies when `breakout_groups` is true, regardless of other attributes (e.g., `remote_attendees` or `large_meeting`).  

**Unresolved Alternatives:**  
- **Untested Possibilities:**  
  - Whether other attributes (e.g., `large_meeting` or `remote_attendees`) independently affect device states.  
  - Whether devices **a** and **b** are always required (they were left on in this case but could be context-dependent).  
- **Excluded Possibilities:**  
  - The requirement for device **c** when `breakout_groups` is true (it was turned off in this instance and the task succeeded).  

**Caveat:**  
This rule is derived from a single example and cannot confirm **always** or **never** requirements. Further testing is needed to validate consistency across different booking attributes.  

---  
*Trajectory R05 confirms the necessity of devices d and f and the deactivation of c when breakout_groups is true.*
