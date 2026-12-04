---
name: multi-select-mr03-r05
description: |
  Provisional Skill: Breakout Group Setup with Large Meetings
---

### Provisional Skill: Breakout Group Setup with Large Meetings

**Observed Rule**: When `breakout_groups` and `large_meeting` are both true, devices **d**, **e**, and **f** should be turned on. Device **c** should be turned off in this configuration. Devices **a** and **b** remain on regardless of the booking attributes in this case.

**Applicability**:  
- This rule applies to the specific combination of `breakout_groups: true` and `large_meeting: true` (as seen in trajectory **R05**).  
- The inclusion of **d**, **e**, and **f** correlates with the need for breakout groups in a large meeting, possibly supporting additional audiovisual or communication tools.  
- **c** was turned off, suggesting it may be unused or conflicting in this setup.  

**Unresolved Alternatives**:  
- **Untested Possibilities**:  
  - Whether **a** and **b** are always required (e.g., for lighting or core AV) or depend on other attributes (e.g., `remote_attendees`).  
  - Whether **d**, **e**, and **f** are specifically tied to `breakout_groups` or other factors like `remote_attendees`.  
- **Excluded Possibilities**:  
  - No evidence supports that **c** is required when `breakout_groups` and `large_meeting` are true (it was explicitly turned off here).  
  - No evidence suggests **a** or **b** are conditional on `remote_attendees` (they remained on despite remote attendees).  

**Caveats**:  
- This is a provisional conclusion from a single episode. Other configurations (e.g., `breakout_groups: false` or `large_meeting: false`) may require different device states.  
- Alternative explanations (e.g., **d**, **e**, **f** being for `remote_attendees`) are not ruled out but lack supporting evidence here.  

**Trajectory Reference**:  
- **R05**: `breakout_groups: true`, `large_meeting: true` → Final on-list: **a, b, d, e, f**.
