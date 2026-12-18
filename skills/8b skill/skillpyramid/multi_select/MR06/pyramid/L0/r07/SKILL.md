---
name: multi-select-mr06-r07
description: |
  Skill: Device Requirements for Small In-Person Meetings with Breakout Groups
---

### Skill: Device Requirements for Small In-Person Meetings with Breakout Groups  
**Supported Rule**:  
When `large_meeting` is false, `remote_attendees` is false, `training` is false, `presentation` is false, and `breakout_groups` is true, the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, and **Shared whiteboard link (f)**.  

**Applicability**:  
- **Main lighting (a)**: Always required for basic room readiness.  
- **Door occupancy sign (b)**: Required to indicate in-person attendance.  
- **Shared whiteboard link (f)**: Required for breakout groups to enable collaborative tools.  

**Excluded Possibilities**:  
- **Video conferencing terminal (d)** is excluded because `remote_attendees` is false.  
- **Projector (c)** and **Lectern amplification (e)** are excluded due to absence of `presentation` and `training`.  

**Unresolved Alternatives**:  
- The role of **Decorative lights (y)** or **Background music (x)** remains undetermined, as the trajectory does not address their necessity. These could be context-dependent but are not ruled out by the evidence.  

**Evidence**:  
- Trajectory R07 enables **a**, **b**, and **f** successfully, aligning with the conditions.  
- The final `ready()` call confirms the correct device set, with no penalties for missing devices.  

**Limitation**:  
This rule applies only to the specific combination of attributes in this instance. A single example cannot establish universal rules for all scenarios.
