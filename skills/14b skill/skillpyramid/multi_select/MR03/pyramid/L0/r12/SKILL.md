---
name: multi-select-mr03-r12
description: |
  Provisional Skill for Instance R12
---

### Provisional Skill for Instance R12

**Supported Rule:**  
When `presentation` and `training` are both **true**, devices **a, b, c, d** must be **on**, and devices **f, y** must be **off**.  

**Evidence for Inclusion:**  
- In trajectory R12, the booking attributes included `presentation: true` and `training: true`.  
- The successful task required turning **on** devices **b** and **d** (initially off) and turning **off** devices **f** and **y** (initially on).  
- The final on-list `[a, b, c, d]` matches the target state for this setup.  

**Evidence for Exclusion:**  
- Devices **f** and **y** were explicitly turned off during the task, ruling out their necessity in this configuration.  
- Attributes `remote_attendees: false`, `large_meeting: false`, and `breakout_groups: false` were not associated with any device state changes in this case.  

**Unresolved Alternatives:**  
- The policy allows for device states to depend on **up to two attributes**. While `presentation` and `training` are both true here, it is unclear whether **either** attribute alone could suffice for this setup.  
- Other combinations (e.g., `presentation: true` with `breakout_groups: true`) are untested and could yield different device requirements.  

**Applicability:**  
This rule applies to bookings where `presentation` and `training` are both **true**, but further data is needed to confirm whether these attributes are the **only** triggers for this configuration.  

**Citations:**  
- Trajectory R12: `booking.presentation=true`, `booking.training=true`, `steps` confirming device states.
