---
name: multi-select-mr05-r19
description: |
  Provisional Skill: Presentation & Training Setup
---

### Provisional Skill: Presentation & Training Setup

**Supported Rules:**
- When `presentation` and `training` are both **true**, devices **a**, **c**, **e**, and **x** should be **on**.  
  *Evidence:* In trajectory **R19**, these devices were activated during the attempt, aligning with the booking's `presentation: true` and `training: true` attributes. The final on-list included these devices, though the task failed, suggesting incomplete or incorrect targeting of other devices.

**Applicability:**
- This rule applies to scenarios with **presentation** and **training** enabled. It does not address `large_meeting`, `remote_attendees`, or `breakout_groups` in this case, as they were **false** in R19.

**Unresolved Cases:**
- **Untested Possibility:** Devices **b** and **y** were initially on but not explicitly addressed in the steps. Their status in the final on-list (b: on, y: off) may depend on other attributes not tested here (e.g., `large_meeting` or `remote_attendees`).
- **Excluded Possibility:** The failure of `task_success` in R19 does not confirm whether additional devices (e.g., **d**, **f**) should be off or if the final on-list missed required devices (e.g., **g**, **h**). No evidence rules out these alternatives.

**Caveat:**  
A single episode cannot establish **always** or **never** rules. This skill reflects a provisional pattern observed in R19 but requires validation across other episodes with matching attributes.
