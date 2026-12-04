---
name: multi-select-mr03-r19
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When `breakout_groups` is **true**, devices **a** and **e** should be **on**. When `large_meeting` is **true**, device **d** should be **off**.  

**Applicability:**  
- **Evidence:** In trajectory R19, the booking had `breakout_groups: true` and `large_meeting: true`. The assistant turned on **a** and **e** (earning rewards) and turned off **d** (earning a reward). However, the task failed, suggesting other devices (e.g., **y**) or attributes might also influence the setup.  
- **Attributes Tested:** The rule applies to `breakout_groups` and `large_meeting`.  

**Unresolved Cases:**  
- **Untested Possibility:** Device **y** being turned off may be unrelated to the booking attributes or may depend on another attribute (e.g., `remote_attendees`).  
- **Excluded Possibility:** The initial state of **d** being on is inconsistent with `large_meeting: true`, as the assistant turned it off and earned a reward. This suggests **d** should be **off** when `large_meeting` is true.  

**Alternative Explanations:**  
- The failure to complete the task may stem from missing rules (e.g., dependencies on `presentation` or `training`) or incorrect assumptions about device roles.  
- Device **f** and **x** were left on in the final state, but their required status is unresolved.  

**Citations:**  
- Trajectory R19: `breakout_groups: true` → devices **a** and **e** were turned on.  
- Trajectory R19: `large_meeting: true` → device **d** was turned off.  

**Note:** A single example cannot confirm always/never rules. Further data is needed to validate these inferences.
