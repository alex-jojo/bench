---
name: multi-select-mr06-r08
description: |
  Skill: Device Configuration for Training and Large Meetings
---

### Skill: Device Configuration for Training and Large Meetings  
**Rules:**  
- When `training` is true **and** `large_meeting` is true, **require devices `a` and `b` to be on** (tested in R08).  
- When `training` is true **and** `large_meeting` is true, **require device `f` to be off** (tested in R08).  
- Devices `d` and `e` are left unchanged from initial state (initially on, remained on in final state).  

**Applicability:**  
- Applies only to bookings with `training: true` and `large_meeting: true`.  
- Does not apply to cases with `breakout_groups: true` or `presentation: true` (untested).  

**Unresolved Alternatives:**  
- **Device `f`'s off state** may depend on `remote_attendees: true` (untested; this instance does not isolate this dependency).  
- **Devices `d` and `e`** could be required by `remote_attendees: true` or other attributes (untested).  
- **Device `a` and `b`** might relate to audiovisual equipment for remote attendees (untested).  

**Evidence:**  
- R08: `training: true`, `large_meeting: true`, `remote_attendees: true` → `a` and `b` turned on, `f` turned off.  
- No conflicting evidence in this instance.  

**Exclusions:**  
- `breakout_groups: false` does not rule out other configurations (e.g., `f` could be on in other cases).  
- `presentation: false` does not affect device rules here.  

**Limitation:**  
This skill is derived from a single episode and cannot generalize to all scenarios. Other attributes (e.g., `remote_attendees`) may influence device states in different contexts.
