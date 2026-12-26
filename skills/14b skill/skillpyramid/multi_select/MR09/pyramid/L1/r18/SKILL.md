---
name: multi-select-mr09-r18
description: |
  Provisional Skill for Instance R18 with reuse reference
---

### Provisional Skill for Instance R18

**Supported Rules:**  
- [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees is true | provides: Enable video conferencing terminal (d)]  
- **Main lighting (a)** is likely always required (enabled first and rewarded).  
- **Lectern amplification (e)** is required for training sessions (enabled and rewarded here).  

**Applicability:**  
For a training session (`training=true`) with remote attendees (`remote_attendees=true`), devices **a**, **d**, and **e** are required. However, the final outcome (`task_success=false`) indicates that additional devices may be needed.  

**Unresolved Cases:**  
- **Projector (c)** or **shared whiteboard link (f)** might be required for training sessions, but this episode did not test them.  
- **Door occupancy sign (b)** or **background music (x)** are untested and not ruled out.  

**Evidence:**  
- Reuse of **enable-video-conferencing-when-remote** confirms necessity of device d for remote attendees.  
- **a** and **e** were rewarded, but their universal necessity is not confirmed (other episodes may vary).  

**Untested Possibility:**  
- **Projector (c)** may be required for large meetings (`large_meeting=true`) but was not enabled here.  
- **Shared whiteboard link (f)** might be needed for training sessions but was untested.  

**Excluded Possibility:**  
- **Decorative lights (y)** or **background music (x)** are not required in this context (no reward or inclusion in the on-list).  

This skill delegates video conferencing setup to the shared capability while maintaining scenario-specific requirements for training sessions.
