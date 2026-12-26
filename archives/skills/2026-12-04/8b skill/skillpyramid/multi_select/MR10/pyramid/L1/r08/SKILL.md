---
name: multi-select-mr10-r08
description: |
  Provisional Skill: Device Configuration for Training with Large Remote Meetings (with shared breakout group rules)
---

### Provisional Skill: Device Configuration for Training with Large Remote Meetings (with shared breakout group rules)

**Purpose**  
Enforce device states for training sessions, including shared breakout group requirements: activate 'a' and 'b', deactivate 'y' when training and breakout_groups are true, and manage other devices based on large_meeting and remote_attendees.

**When to Use**  
- `training` is true  
- `large_meeting` is true  
- `remote_attendees` is true  
- `breakout_groups` is true (triggers shared breakout group rules)  

**Inputs / Expected Context**  
- Booking attributes: `training: true`, `large_meeting: true`, `remote_attendees: true`, `breakout_groups: true`  
- Initial device states may vary  

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]  
2. Keep devices **d** and **e** on if `large_meeting` is true  
3. Turn off device **f** if `training` is true  

**Verification**  
- Confirm `a` and `b` are on (shared breakout group rules)  
- Confirm `y` is off (shared breakout group rules)  
- Confirm `d` and `e` are on if `large_meeting` is true  
- Confirm `f` is off if `training` is true  

**Constraints / Guardrails**  
- Only applies when `training`, `large_meeting`, and `remote_attendees` are true  
- Shared breakout group rules (a, b on, y off) take precedence when `breakout_groups` is true  
- Preserves existing rules for other attribute combinations  
- Does not modify devices unrelated to the specified conditions  

**Output**  
- Devices 'a' and 'b' are on (shared breakout group rules)  
- Device 'y' is off (shared breakout group rules)  
- Devices 'd' and 'e' are on if `large_meeting` is true  
- Device 'f' is off if `training` is true
