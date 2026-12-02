---
name: multi-select-mr07-r17
description: |
  Skill: Room Setup for Presentation and Remote Attendance with Large Group
---

### Skill: Room Setup for Presentation and Remote Attendance with Large Group

**Rules:**  
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: devices a and b on]  
2. **Device d** must be turned **on** if `large_meeting` is **true**.  
3. **Devices c and e** are **always on** regardless of attributes.  

**Applicability:**  
- This rule applies to the trajectory **R17**, where `presentation: true`, `remote_attendees: true`, `large_meeting: true`, and `training: false`, `breakout_groups: false`.  
- The observed steps (activating `a`, `b`, `d`) align with the attributes, confirming the necessity of these devices for the described conditions.  

**Unresolved Alternatives:**  
- **Device c and e** could theoretically be conditionally required, but the initial state in R17 already includes them as on, and no evidence contradicts their constant state.  
- **Device d** might also depend on other attributes (e.g., `training`), but the trajectory does not test this.  

**Excluded Possibilities:**  
- **Device a or b** is not required for `presentation` or `remote_attendees` alone (e.g., if only `presentation` were true, but R17’s setup includes both).  
- **Device d** is not required for smaller groups, as the policy explicitly ties it to `large_meeting`.  

**Evidence:**  
- Trajectory **R17** successfully activated `a`, `b`, and `d` under the given attributes, with `c` and `e` already on.  
- The final `on` list (`a`, `b`, `c`, `d`, `e`) matches the target state, confirming the rules.  

**Limitations:**  
- This skill applies to the specific combination of attributes in R17. Other scenarios (e.g., `training: true`) may require additional devices not tested here.
