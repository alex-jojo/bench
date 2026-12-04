---
name: multi-select-mr05-r12
description: |
  Provisional Skill
---

### Provisional Skill  
**When `training` is true and `presentation` is true, devices a, b, c, and e must be on.**  

#### Observations  
- In trajectory **R12**, the booking had `training: true` and `presentation: true`. The final on-list included **a, b, c, e** (after turning off f and y). The task succeeded, confirming these devices were required under these conditions.  
- The initial state had **a, c, f, y** on, but **f** and **y** were explicitly turned off during the process, suggesting they are **not required** when `training` and `presentation` are both true.  

#### Inclusion and Exclusion  
- **Included**: Devices **a, b, c, e** are required when `training` and `presentation` are true.  
- **Excluded**: Devices **f** and **y** are not required under these conditions.  

#### Unresolved Alternatives  
- **Untested possibilities**: The policy allows for rules based on up to two attributes. This skill assumes `training` and `presentation` together are the key, but other combinations (e.g., `presentation` alone or `training` with `remote_attendees`) are untested.  
- **Alternative explanations**: The device roles (e.g., projector, screen, lighting) are inferred from the on-list changes but not explicitly defined. Other attributes (e.g., `large_meeting`, `breakout_groups`) were false here and may influence other scenarios.  

#### Applicability  
This rule applies to bookings with **both `training: true` and `presentation: true`**. It does not address cases where only one of these attributes is true or where other attributes (e.g., `remote_attendees`) are true.  

**Cited evidence**: Trajectory R12, steps 1–5, final on-list `["a","b","c","e"]`, task_success: true.
