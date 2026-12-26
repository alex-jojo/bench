---
name: multi-select-mr08-r09
description: |
  Skill: Device Configuration for Large Meetings with Presentation
---

### Skill: Device Configuration for Large Meetings with Presentation  
**Rules:**  
1. **When `presentation` is true**, turn on device `a`.  
2. **When `large_meeting` is true**, turn on devices `b`, `c`, and `e`.  
3. **When `remote_attendees` is false**, turn off device `x`.  
4. **When `breakout_groups` is false**, turn off device `d`.  

**Observations:**  
- The successful trajectory confirms that devices `a`, `b`, `c`, and `e` were activated, while `d` and `x` were deactivated.  
- The policy aligns with the booking attributes: `presentation: true`, `large_meeting: true`, `remote_attendees: false`, and `breakout_groups: false`.  
- Device `x` was initially on but turned off, matching the rule for `remote_attendees: false`.  
- Device `d` was initially on but turned off, matching the rule for `breakout_groups: false`.  

**Unresolved Alternatives:**  
- The activation of device `e` could stem from an untested possibility (e.g., a rule tied to `training` or an implicit requirement for large meetings). However, the evidence rules out `training: true` (as `training` is explicitly false in this case).  

**Citations:**  
- Trajectory `R09` shows device `e` was turned on, supporting its inclusion in the target state.  
- The final `ready()` call confirms the room met the policy requirements.
