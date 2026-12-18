---
name: multi-select-mr01-r03
description: |
  Skill: Device Enablement for Training with Remote Attendees and Presentation
---

### Skill: Device Enablement for Training with Remote Attendees and Presentation  
**Supported Rules**:  
- [reuse skill: main-lighting | when: any meeting setup | provides: basic room illumination]  
- [reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (confirmed by trajectory step 1, reward 1).  
- **Projector (c)** is required for `presentation` (enabled in step 3, reward 1).  
- **Door occupancy sign (b)** is required for `large_meeting` (enabled in step 4, reward 1).  

**Excluded Possibilities**:  
- **Shared whiteboard link (f)** is not required here because `breakout_groups` is false (trajectory does not enable f, and the final success confirms no need).  
- **Background music (x)** and **decorative lights (y)** are not required for this configuration (not enabled, no evidence of necessity).  

**Unresolved Alternatives**:  
- The **door occupancy sign (b)** might be context-dependent (e.g., required for large groups but optional for smaller ones), but the trajectory confirms its inclusion for this case.  

**Applicability**: This rule set applies when `training`, `large_meeting`, `remote_attendees`, and `presentation` are true, and `breakout_groups` is false. Trajectory R03 validates this configuration.
