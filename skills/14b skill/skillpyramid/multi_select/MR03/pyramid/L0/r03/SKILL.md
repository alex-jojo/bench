---
name: multi-select-mr03-r03
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
When `training` is **true** and `breakout_groups` is **true**, the following device states are required:  
- **Turn on:** Devices `a`, `b`, and `d`.  
- **Turn off:** Device `y`.  

**Observations from Trajectory R03:**  
- The booking attributes included `training: true` and `breakout_groups: true`.  
- Devices `a`, `b`, and `d` were activated (earning rewards), and `y` was deactivated.  
- Despite calling `ready()`, the task failed (`task_success: false`), indicating the final state did not fully meet the policy.  

**Unresolved Cases:**  
- The failure suggests additional devices (e.g., `e`, `f`) may be required or other conditions (e.g., `large_meeting`, `presentation`) might interact with this setup.  
- No evidence rules out the need for `e` or `f` in this configuration.  

**Alternative Explanations:**  
- The policy might require more devices to be on (e.g., `e` and `f`), or `y` might be conditionally required based on other attributes.  
- The failure could stem from an incomplete setup (e.g., missing a device toggle) rather than incorrect rules.  

**Applicability:**  
This rule applies to bookings with `training: true` and `breakout_groups: true`. Other attributes (e.g., `presentation`, `remote_attendees`) are not tested here and may influence the policy.  

**Citations:**  
- Trajectory R03: `training: true`, `breakout_groups: true`, final on-list `["a", "b", "d", "e", "f"]`, `task_success: false`.
