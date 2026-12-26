---
name: multi-select-mr06-r18
description: |
  Provisional Skill for Room Setup (Instance R18)
---

### Provisional Skill for Room Setup (Instance R18)

**Observations from R18:**  
- **Booking Attributes:** `remote_attendees: true`, `large_meeting: true`, `presentation: false`, `training: false`, `breakout_groups: false`.  
- **Initial State:** Devices `b`, `c`, `e` were on.  
- **Actions Taken:**  
  1. Turned on `a` (rewarded).  
  2. Turned off `c` and `e` (rewarded).  
  3. Called `ready` (no reward).  
- **Final State:** Devices `a` and `b` were on.  
- **Outcome:** `task_success: false`.  

**Supported Rule (Provisional):**  
When `remote_attendees: true` and `large_meeting: true`, **device `a` should be on**, and **devices `c` and `e` should be off**.  

**Applicability:**  
This configuration aligns with the observed steps (turning on `a`, turning off `c` and `e`) but **did not achieve success**, suggesting the rule may be incomplete or context-dependent.  

**Unresolved Alternatives:**  
- The failure could indicate an **additional requirement** (e.g., device `b` must remain on, or another device must be toggled).  
- The target state might require **more than just `a` and `b`** to be on (e.g., if `large_meeting` demands extra equipment).  

**Excluded Possibilities:**  
- The evidence rules out configurations where `a` is off (as it was rewarded when turned on).  
- The failure does not confirm that `c` or `e` should remain on (as their deactivation was rewarded but insufficient).  

**Caveat:**  
This rule is provisional and based on a single episode. Further data is needed to validate or refine it.  

---  
**Cited Trajectory:** R18 (observation: `task_success: false` after setting `a` on and `c`, `e` off).

## Workflow
1. Check if `remote_attendees` and `large_meeting` are both true.
2. If true, turn on device `a` and turn off devices `c` and `e`.
3. [reuse skill: breakout-group-device-configuration | when: breakout_groups is true | provides: device configuration for breakout groups]
4. Call `ready()` to confirm the room setup.
