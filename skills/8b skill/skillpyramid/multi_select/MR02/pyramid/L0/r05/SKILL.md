---
name: multi-select-mr02-r05
description: |
  Skill: Device Configuration for Remote and Large Meetings with Breakout Groups
---

### Skill: Device Configuration for Remote and Large Meetings with Breakout Groups

**Supported Rules:**  
When `remote_attendees` is **true**, `large_meeting` is **true**, and `breakout_groups` is **true**, the devices **d**, **e**, and **f** must be **on**. Devices **a** and **b** are left **on** regardless of other attributes (possibly due to general room functionality). Device **c** is **off** in this scenario, suggesting it is not required for the target state under these conditions.  

**Applicability:**  
This rule applies specifically to the booking attributes observed in **R05** (remote_attendees: true, large_meeting: true, breakout_groups: true). The trajectory confirms that turning on **d**, **e**, and **f** (rewarded in steps 2–4) and leaving **a** and **b** on (initial state) achieves the target state.  

**Unresolved Alternatives:**  
- Device **a** and **b** might be required based on other attributes (e.g., `training` or `presentation`), but these are **false** in this case.  
- Device **c** could be tied to `training` (which is false here), but its deactivation in this case does not rule out its necessity in other scenarios.  
- The exact mapping of devices to attributes (e.g., **d**, **e**, **f** for remote/large breakout groups) is inferred from this single example and may vary in other contexts.  

**Evidence Cited:**  
- **R05** steps 2–4: Turning on **d**, **e**, **f** (rewarded 1 each) aligns with the final on-list.  
- **R05** step 1: Device **c** was turned off, indicating it was not required for the target state.  
- **R05** final state: **a**, **b**, **d**, **e**, **f** are on, confirming the rule.  

This skill is provisional and applies only to the specific conditions in **R05**. Other cases may require additional rules or exceptions.
