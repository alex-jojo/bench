---
name: multi-select-mr03-r06
description: |
  Skill that delegates device requirements to a reusable attribute-based rule set
---

### Skill:  
**When** a booking is for a training session (`training = true`), includes remote attendees (`remote_attendees = true`), involves a presentation (`presentation = true`), and no breakout groups (`breakout_groups = false`), **reuse** the device requirements rule set.  

### Evidence:  
- **Required devices**: The trajectory enabled `c` (Projector) for the presentation, `d` (Video conferencing terminal) for remote attendees, and `a`/`b` (Main lighting and Door occupancy sign) as standard setup elements. Rewards for these steps (`reward = 1`) confirm their inclusion.  
- **Excluded devices**: `e` (Lectern amplification) and `f` (Shared whiteboard link) were not enabled, aligning with `breakout_groups = false` (no small group work) and `large_meeting = false` (no need for additional audio/whiteboard tools).  

### Untested Possibilities:  
- Could `a` (Main lighting) be required for all meetings, regardless of attributes?  
- Might `b` (Door occupancy sign) depend on `remote_attendees` or `training`?  

This example does not establish universal rules, but the observed pattern aligns with the attributes listed.

[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true and remote_attendees = true and presentation = true and breakout_groups = false | provides: conditional device enablement]
