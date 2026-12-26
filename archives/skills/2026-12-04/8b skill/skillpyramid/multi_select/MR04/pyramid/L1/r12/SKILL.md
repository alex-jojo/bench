---
name: multi-select-mr04-r12
description: |
  Device Configuration for Training & Presentation with Attribute-based Reuse
---

### Device Configuration for Training & Presentation  
**Rules:**  
1. [reuse skill: set-device-states-by-attributes | when: presentation and training are true | provides: attribute-based device state determination]  
2. **Ensure device `a` remains on** regardless of attributes.  

**Applicability:**  
- Applies to bookings with `presentation = true`, `training = true`, `remote_attendees = false`, `large_meeting = false`, and `breakout_groups = false`.  

**Unresolved Alternatives:**  
- Device `a`'s constant state may require explicit enforcement due to potential conflicts with other rules.  

**Evidence:**  
- Trajectory R12 confirms this setup succeeded with `["a", "b", "d"]` as the final on-list.  
- Device `a`'s state is preserved through explicit enforcement.  

**Caveat:** This skill is provisional and applies only to the observed attributes and devices. Alternative configurations may exist for different attribute combinations.
