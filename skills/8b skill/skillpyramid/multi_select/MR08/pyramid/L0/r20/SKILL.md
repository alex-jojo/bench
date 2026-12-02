---
name: multi-select-mr08-r20
description: |
  Skill: Device Configuration for Training Sessions with Remote Attendees
---

### Skill: Device Configuration for Training Sessions with Remote Attendees

**Supported Rules:**  
1. **Training Requirement:** When `training` is true, devices **a**, **c**, and **e** must be **on**.  
   - *Evidence:* In this case, `training` was true, and these devices were explicitly turned on during the setup.  
   - *Applicability:* This rule applies when `training` is true, regardless of other attributes.  

2. **Remote Attendees and Device Off:** When `remote_attendees` is true, devices **x** and **y** must be **off**.  
   - *Evidence:* `remote_attendees` was true, and these devices were turned off during the setup.  
   - *Applicability:* This rule applies when `remote_attendees` is true, even if other attributes (e.g., `breakout_groups`) are also true.  

**Unresolved Alternatives:**  
- **Breakout Groups Impact:** The `breakout_groups` attribute was true, but no devices were explicitly adjusted for this condition. It remains unclear whether additional devices are required for breakout groups or if this attribute was already satisfied by the training setup.  
- **Large Meeting Override:** The `large_meeting` attribute was false, but no evidence links this to device states.  

**Excluded Possibilities:**  
- **Large Meeting Requirement:** The `large_meeting` attribute being false does not rule out the need for specific devices (e.g., **x** or **y**) in other scenarios.  
- **Presentation Dependency:** The `presentation` attribute was true, but no devices were adjusted for this, leaving alternative explanations open.  

**Citations:**  
- Trajectory `R20` shows `training` and `remote_attendees` directly influenced device states.  
- The final `on` list (`["a","b","c","d","e","f"]`) confirms devices **a**, **c**, **e** were required for training, while **x** and **y** were explicitly turned off for remote attendees.  

**Limitations:**  
This skill is derived from a single instance and cannot establish universal rules. Other scenarios may require additional device adjustments based on untested attributes like `breakout_groups`.
