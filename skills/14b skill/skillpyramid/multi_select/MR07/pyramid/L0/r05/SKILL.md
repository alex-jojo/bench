---
name: multi-select-mr07-r05
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Observed Rule**:  
When `breakout_groups` is true and `remote_attendees` is true, devices **d**, **e**, and **f** should be turned on, while device **c** should be turned off. Devices **a** and **b** remain on regardless of the booking attributes in this instance.

**Evidence**:  
- In trajectory **R05**, the booking had `breakout_groups: true` and `remote_attendees: true`.  
- Initial state had **c** on, but it was turned off during the setup.  
- Devices **d**, **e**, and **f** were turned on, contributing to the final on-list `["a", "b", "d", "e", "f"]`.  
- Task success confirms this configuration matched the target state for the booking.  

**Unresolved Alternatives**:  
- The policy allows device states to depend on up to two attributes. Here, **d**, **e**, and **f** being on might depend on `breakout_groups` and `remote_attendees`, but this is untested in other scenarios.  
- Device **c** was turned off in this case, but no evidence rules out its use in other configurations (e.g., if `large_meeting` were false).  
- Devices **a** and **b** were left on initially and remained on, but their requirement is not explicitly tied to any attribute in this instance.  

**Untested Possibility**:  
- Whether **a** and **b** are always required (e.g., for lighting or base infrastructure) or if their state depends on other attributes (e.g., `presentation`).  
- Whether `large_meeting: true` independently affects device states (e.g., requiring additional equipment).  

**Conclusion**:  
This trajectory supports a provisional rule for `breakout_groups` and `remote_attendees` requiring **d**, **e**, **f** on and **c** off. However, alternative explanations and dependencies remain unresolved.
