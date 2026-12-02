---
name: multi-select-mr04-r17
description: |
  Skill: Device Activation for Large Meetings with Remote Attendees using attribute-based rules
---

### Skill: Device Activation for Large Meetings with Remote Attendees  
**Rules**:  
- **Required devices**: When `large_meeting` is true **and** `remote_attendees` is true, activate devices **a**, **b**, and **d**.  
- **Exclude**: Devices **c** and **e** are left as-is (initially on, no action required).  
- **Applicability**: This rule applies only to bookings with `large_meeting: true` and `remote_attendees: true`, and no `training` or `breakout_groups`.  

**Evidence**:  
- Trajectory **R17** shows success by turning on **a**, **b**, and **d** under these conditions.  
- Initial state had **c** and **e** on, which matched the target state (no action needed).  
- The policy’s fixed setup logic aligns with this pattern, as the final on-list includes **a**, **b**, **c**, **d**, **e**.  

**Unresolved Alternatives**:  
- Could **a**, **b**, or **d** be tied to other attributes (e.g., `presentation`)? The evidence does not confirm or deny this.  
- Could `training` or `breakout_groups` influence device states in other cases? This example does not test those scenarios.  

**Excluded Possibility**:  
- The evidence rules out the need to toggle **c** or **e** in this case, as they were already correct.  

**Limitation**:  
- This rule is provisional and applies only to the observed conditions. A single example cannot establish universal rules.

[reuse skill: set-device-states-by-attributes | when: large_meeting: true and remote_attendees: true and training: false and breakout_groups: false | provides: activate devices a, b, d]
