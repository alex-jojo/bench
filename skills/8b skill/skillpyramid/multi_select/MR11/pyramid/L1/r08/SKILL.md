---
name: multi-select-mr11-r08
description: |
  Provisional Device Requirements for Training with Breakout Groups (No Remote Attendees) using reusable device enablement logic
---

**Skill: Provisional Device Requirements for Training with Breakout Groups (No Remote Attendees)**  
**Supported Rules:**  
- [reuse skill: device-enablement-by-attribute | when: training = true and breakout_groups = true and remote_attendees = false | provides: enables e, f based on attributes]  
- **Always required:** `y` (Decorative lights).  

**Evidence:**  
- The device-enablement-by-attribute skill handles core device requirements for `training`, `breakout_groups`, and `remote_attendees` attributes.  
- `y` (Decorative lights) remains always required as it is explicitly needed for this configuration.  
- `d` (Video conferencing terminal) is excluded when `remote_attendees` is false, as confirmed by trajectory R08's failure when enabled.  

**Unresolved Alternatives:**  
- `c` (Projector) is not required since `presentation` is false.  
- `x` (Background music) is optional and not included.  

**Applicability:** This rule set applies to training sessions with `breakout_groups` = true, `remote_attendees` = false, and `presentation` = false.
