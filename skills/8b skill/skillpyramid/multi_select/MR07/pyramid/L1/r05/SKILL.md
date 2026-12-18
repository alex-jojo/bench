---
name: multi-select-mr07-r05
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees and Large Groups
---

### Provisional Skill: Device Requirements for Training with Remote Attendees and Large Groups

**Supported Rules**  
- **Main lighting (a)** is required for all bookings, as it was enabled in the trajectory and confirmed as necessary.  
- **Video conferencing terminal (d)** is required when **remote_attendees** is true (confirmed by reward for enabling d).  
- **Lectern amplification (e)** is required for **training** sessions (confirmed by reward for enabling e).  
- **Door occupancy sign (b)** is required for **large_meeting** (confirmed by reward for enabling b).  

**Applicability**  
These rules apply when:  
- `training` is true,  
- `remote_attendees` is true,  
- `large_meeting` is true,  
- `presentation` is false,  
- `breakout_groups` is false.  

**Unresolved Alternatives**  
- **Projector (c)**: Not used here, but could be required if `presentation` were true. The absence of a presentation in this case rules it out.  
- **Shared whiteboard link (f)**: Not required because `breakout_groups` is false.  
- **Background music (x)** and **Decorative lights (y)**: No evidence supports their necessity in this configuration.  

**Evidence**  
- Trajectory **R05** enabled devices **a, b, d, e** successfully, with rewards for each, and the final `ready()` call succeeded.  
- Historical records confirm that all devices start off, and the on-list must match the required set.  

**Excluded Possibilities**  
- **Projector (c)** is excluded due to `presentation` being false.  
- **Breakout group devices (f)** are excluded due to `breakout_groups` being false.  

**Limitations**  
This skill applies to the specific conditions in **R05**. A single example cannot establish universal rules (e.g., `large_meeting` might sometimes require additional devices in other contexts).

[reuse skill: attribute-to-device-mappings | when: training, remote_attendees, large_meeting | provides: a, b, d, e]
