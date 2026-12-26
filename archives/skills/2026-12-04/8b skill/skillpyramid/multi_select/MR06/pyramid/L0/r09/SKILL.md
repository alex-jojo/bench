---
name: multi-select-mr06-r09
description: |
  Skill: Provisional Rule for Large Meetings
---

### Skill: Provisional Rule for Large Meetings  
**Supported by Trajectory R09**  
When `large_meeting` is true, the required devices are **a, b, c** (on) and **d, x** (off). This aligns with the observed steps where these devices were adjusted to match the final on-list `["a", "b", "c"]`.  

**Evidence**:  
- The booking attributes `large_meeting: true` and `presentation: true` (though presentation was not directly tied to device changes).  
- The initial state had `d` and `x` on, but they were explicitly turned off during the steps, confirming they were not part of the target state.  
- Devices `a` and `c` were turned on, matching the final on-list.  

**Unresolved Alternatives**:  
- Could `presentation: true` have influenced the need for devices `a` or `c`? The evidence does not explicitly link this, but the rule focuses on `large_meeting` as the primary driver.  
- Could other attributes (e.g., `training: false`) affect device states? No direct evidence here, but the policy allows for up to two attributes per device.  

**Excluded Possibility**:  
- The evidence rules out the need for `d` or `x` to remain on in this case, as they were explicitly turned off.  

**Limitation**:  
This rule is provisional and applies only to the observed case. Other scenarios (e.g., `large_meeting: true` with different attributes) may require additional testing.
