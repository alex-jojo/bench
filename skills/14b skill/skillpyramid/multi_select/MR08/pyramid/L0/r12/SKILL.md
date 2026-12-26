---
name: multi-select-mr08-r12
description: |
  Skill: Device Configuration for Training Sessions with Remote Attendees
---

### Skill: Device Configuration for Training Sessions with Remote Attendees

**Supported Rules:**  
When `training` is true, `presentation` is true, and `remote_attendees` is true, the following devices are required:  
- **d** (Video conferencing terminal) for remote participation.  
- **c** (Projector) for the presentation.  
- **a** (Main lighting) and **e** (Lectern amplification) for presentation visibility and audio.  
- **b** (Door occupancy sign) to indicate room usage.  

**Applicability:**  
This configuration applies to small groups (`large_meeting` = false) staying in one group (`breakout_groups` = false). The inclusion of **b** (door sign) is observed here but remains an untested possibility, as no other episodes confirm its necessity.  

**Unresolved Cases:**  
- Whether **b** is universally required for training sessions or context-specific.  
- Whether other devices (e.g., **x** or **y**) might be excluded or included in similar scenarios.  

**Evidence:**  
Trajectory **R12** successfully enabled **a, b, c, d, e** under these conditions (`task_success` = true). However, a single example cannot establish rules for all cases.  

**Exclusions:**  
- **f** (Shared whiteboard link) and **x/y** (background music, decorative lights) are not required here, but their absence is not definitively ruled out without further data.
