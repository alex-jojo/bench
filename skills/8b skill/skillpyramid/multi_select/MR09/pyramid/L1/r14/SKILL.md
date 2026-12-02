---
name: multi-select-mr09-r14
description: |
  Skill: Provisional Setup Rules for Training with Remote Attendees (with breakout group adjustments)
---

### Skill: Provisional Setup Rules for Training with Remote Attendees (with breakout group adjustments)

**Supported Rules:**  
- **Device `c`**: Required when `remote_attendees` is true (confirmed by reward for turning it on in R14).  
- **Device `e`**: Required when `training` is true (confirmed by reward for turning it on in R14).  
- **Device `y`**: Should be off when `remote_attendees` is true (confirmed by reward for turning it off in R14).  
- **Device `x`**: Must be off when `breakout_groups` is true (reused from device-x-off-breakout-groups).  

**Applicability:**  
These rules apply to bookings where `training` is true, `remote_attendees` is true, and `large_meeting` is false.  

**Workflow:**  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `remote_attendees` is true. If yes, turn on device `c` (reward 1).  
3. Check if `training` is true. If yes, turn on device `e` (reward 1).  
4. Check if `remote_attendees` is true. If yes, turn off device `y` (reward 1).  

**Verification:**  
- Confirm device `x` is off in the final on-list when `breakout_groups` is true.  
- Confirm devices `c` and `e` are on when `remote_attendees` and `training` are true.  
- Confirm device `y` is off when `remote_attendees` is true.  

**Constraints / Guardrails:**  
- Only applies when `training` is true, `remote_attendees` is true, and `large_meeting` is false.  
- Device `x` rule is conditionally applied via reuse when `breakout_groups` is true.  
- Assumes device `x` is part of the device catalog.  
- Does not affect other devices or attributes.  

**Output:**  
- Devices `c` and `e` are on, device `y` is off, and device `x` is off when `breakout_groups` is true, aligning with policy for training with remote attendees and breakout groups.
