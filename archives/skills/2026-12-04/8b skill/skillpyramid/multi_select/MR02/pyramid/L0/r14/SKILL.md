---
name: multi-select-mr02-r14
description: |
  Provisional Skill: Room Setup for Large Meetings with Breakout Groups
---

### Provisional Skill: Room Setup for Large Meetings with Breakout Groups

**Supported Rules:**  
When `large_meeting` is true and `breakout_groups` is true, the following applies:  
- **Device 'a' must be on** (confirmed by the initial state and the final on-list after steps).  
- **Device 'e' must be on** (activated in step 2, contributing to the reward).  
- **Devices 'd' and 'y' must be off** (turned off in steps 1 and 3, respectively, with rewards).  

**Applicability:**  
This rule applies to the booking attributes in **R14** (`large_meeting=true`, `breakout_groups=true`). The steps align with turning off non-essential devices (`d`, `y`) and enabling required ones (`e`).  

**Unresolved Alternatives:**  
- **Device 'a' might not be required** if the policy depends on other attributes (e.g., `training` or `remote_attendees`), but these are false in this case.  
- **Device 'e' could be optional** if the policy prioritizes other attributes (e.g., `presentation`), but this is also false here.  
- **Untested possibility:** A device not explicitly mentioned in the trajectory (e.g., 'f') might be required for breakout groups, but the steps did not address it.  

**Evidence Cited:**  
- **Step 1:** `d` was turned off (rewarded), suggesting it was initially incorrect.  
- **Step 2:** `e` was turned on (rewarded), indicating it was initially off.  
- **Step 3:** `y` was turned off (rewarded), implying it was initially incorrect.  
- **Final state** (`a` and `e` on) matched the target for the observed attributes, but `task_success` was false, possibly due to an untested requirement (e.g., another device).  

**Excluded Possibility:**  
- The initial state (`a`, `d`, `y` on) was not the target, as `d` and `y` were explicitly corrected.  

**Note:** This skill is context-specific to the attributes in R14 and does not generalize to all scenarios.
