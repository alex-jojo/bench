---
name: multi-select-mr11-r18
description: |
  Skill: Device Enablement for Large Meetings with Remote Attendees using shared atomic operations
---

### Skill: Device Enablement for Large Meetings with Remote Attendees using shared atomic operations

**Supported Rules**  
- **[reuse skill: device-enablement-by-attribute | when: large_meeting = true and remote_attendees = true | provides: precise device activation for meeting attributes]**  
  This skill delegates to the atomic device-enablement-by-attribute skill, which handles all required device activations based on meeting attributes.  

**Excluded Possibilities**  
- **Shared Whiteboard Link (f)** is not required when `breakout_groups` is false (no evidence supports its inclusion in this context).  
- **Background Music (x)** and **Decorative Lights (y)** remain excluded per policy.  

**Unresolved Alternatives**  
- The necessity of **Lectern Amplification (e)** for `large_meeting` without a presentation remains untested.  
- Whether **Door Occupancy Sign (b)** is always required for `large_meeting` or only under specific subconditions.  

**Citations**  
- Policy: Devices are enabled based on at most two attributes, with no assumption about names matching request attributes.  
- Trajectory R18: Enabled `d`, `b`, `a`, and `e` under `large_meeting` = true, `remote_attendees` = true, and `training` = false.  

This skill applies to instances where `large_meeting` and `remote_attendees` are true, delegating device activation to the canonical device-enablement-by-attribute skill.
