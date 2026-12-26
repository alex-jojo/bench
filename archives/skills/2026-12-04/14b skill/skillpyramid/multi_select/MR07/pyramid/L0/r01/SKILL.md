---
name: multi-select-mr07-r01
description: |
  Provisional Skill for Breakout Group Setup
---

### Provisional Skill for Breakout Group Setup

**Supported Rule:**  
When `breakout_groups` is **true**, device **f** must be **on**. This is supported by the successful task in trajectory **R01**, where `breakout_groups: true` and device **f** was explicitly turned on to achieve the target state. The final on-list `["a", "b", "f"]` confirms this requirement.

**Applicability:**  
This rule applies to the current booking context where `breakout_groups` is true. Other attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`) are false in this case and do not override this rule.

**Unresolved Alternatives:**  
- **Device a and b**: Their presence in the final on-list (`["a", "b", "f"]`) suggests they may be required under other conditions (e.g., always-on defaults or other attributes). However, this example does not confirm whether they are required here or if their state is coincidental.  
- **Devices d and x**: The initial state included these, but they were turned off during the task. This may indicate they are **not** required when `breakout_groups` is true, but this is not definitively ruled out without additional examples where `breakout_groups` is true and these devices are left on.  

**Evidence Summary:**  
- **Inclusion**: `breakout_groups: true` → device **f** must be on (trajectory R01).  
- **Exclusion**: Devices **d** and **x** were turned off in this case, suggesting they are not required here.  
- **Unresolved**: The role of **a** and **b** remains ambiguous without further data.  

This skill should be tested in future episodes with `breakout_groups: true` to confirm device **f**'s necessity and clarify the status of **a** and **b**.
