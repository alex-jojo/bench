---
name: multi-select-mr12-r18
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**  
When `presentation`, `remote_attendees`, `training`, and `large_meeting` are all **true**, and `breakout_groups` is **false**, devices **a**, **b**, **c**, and **e** are turned **on**. This is inferred from the trajectory where these attributes were set, and the switches were activated in sequence (steps 1–3). The final `ready()` call was accepted (`ok: true`), but the task still failed (`task_success: false`), indicating a mismatch between the achieved state and the target.

**Applicability:**  
This rule applies to bookings with the exact combination of attributes:  
- `presentation: true`  
- `remote_attendees: true`  
- `training: true`  
- `large_meeting: true`  
- `breakout_groups: false`  

**Unresolved Cases:**  
- The failure of `task_success` suggests the final state (`["a", "b", "c", "e"]`) did not meet the hidden target. This could mean:  
  - An additional device (e.g., **d**) was required.  
  - One of the activated devices (**a**, **b**, **c**, or **e**) was incorrectly set.  
  - A device not in the initial or final `on` list (e.g., **f**) was required.  
- No evidence rules out these alternatives, as the target state remains unknown.  

**Citations:**  
- Trajectory **R18** shows the sequence of actions and the final state.  
- The `ready()` call was accepted, but `task_success` was **false**, confirming the state did not fully satisfy the policy.  

**Note:** A single example cannot establish an "always" or "never" rule. Further data is needed to resolve ambiguities about required devices.
