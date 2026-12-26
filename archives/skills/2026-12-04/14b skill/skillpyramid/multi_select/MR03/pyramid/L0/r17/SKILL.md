---
name: multi-select-mr03-r17
description: |
  Provisional Skill for Instance R17
---

### Provisional Skill for Instance R17

**Supported Rule:**  
When `presentation` is true, `remote_attendees` is true, and `large_meeting` is true, the required devices are **a, b, c, d, e**. This is inferred from the successful task outcome where these devices were turned on to achieve readiness.

**Applicability:**  
This rule applies to bookings with the specific combination of attributes:  
- `presentation: true`  
- `remote_attendees: true`  
- `large_meeting: true`  
- `training: false`  
- `breakout_groups: false`  

**Evidence for Inclusion:**  
- The initial state had `c` and `e` on, but the task required turning on `a`, `b`, and `d` to reach the final on-list `["a", "b", "c", "d", "e"]` (steps R17.1–R17.3).  
- The `ready()` call succeeded with all these devices on (R17.4), confirming they were required for readiness under these conditions.  

**Evidence for Exclusion:**  
- `breakout_groups: false` likely excludes devices specific to breakout scenarios (not observed here).  
- `training: false` excludes training-specific devices (not activated in this case).  

**Unresolved Alternatives:**  
- The policy allows for device requirements based on up to two attributes. This rule assumes all three (`presentation`, `remote_attendees`, `large_meeting`) are jointly relevant, but alternative combinations (e.g., `presentation` + `remote_attendees` alone) are not tested.  
- No data confirms whether `a`, `b`, `d` are always required or only under this specific attribute trio.  

**Caveat:**  
This rule is provisional and derived from a single episode. It does not rule out other valid configurations for different attribute combinations. Further testing is needed to validate or refine this pattern.  

---  
**Trajectory ID:** R17  
**Observations Cited:** Steps R17.1–R17.4, task_success: true.
