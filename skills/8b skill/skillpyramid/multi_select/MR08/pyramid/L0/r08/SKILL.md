---
name: multi-select-mr08-r08
description: |
  Skill: Device Configuration for Remote Training Meetings
---

### Skill: Device Configuration for Remote Training Meetings  
**Rules:**  
- **Device 'a'** is required **if** `remote_attendees` is true **and** `training` is true.  
- **Device 'b'** is required **if** `training` is true.  
- **Device 'f'** is **never required** when `remote_attendees` is true **and** `training` is true.  

**Applicability:**  
This rule applies to the booking attributes in trajectory **R08** (`remote_attendees: true`, `training: true`, `large_meeting: true`). The observed setup turned on 'a' and 'b' (rewarded as correct) and turned off 'f' (initially on but corrected).  

**Unresolved Alternatives:**  
- **Device 'd' and 'e'** were left on in the final state. Their status depends on other attributes (e.g., `large_meeting: true` might require them, but this is untested).  
- **Breakout_groups: false** does not explicitly rule out devices requiring smaller group setups, but no evidence is provided here.  

**Excluded Possibility:**  
- **Device 'f'** was not required under the given conditions, ruling out its necessity for remote or training setups in this context.  

**Note:** This skill is derived from a single successful episode and does not generalize to all scenarios. Other attribute combinations may require additional rules.
