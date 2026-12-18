---
name: multi-select-mr01-r01
description: |
  Skill: Device Requirements for Training with Remote Attendees, Presentation, and Breakout Groups
---

### Skill: Device Requirements for Training with Remote Attendees, Presentation, and Breakout Groups

**Supported Rules**  
[reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
[reuse skill: main-lighting | when: meeting occurs | provides: basic illumination]  
- **Video Conferencing Terminal (d)** is required when `remote_attendees` is true.  
- **Projector (c)** is required when `presentation` is true.  
- **Shared Whiteboard Link (f)** is required when `training` or `breakout_groups` is true.  
- **Door Occupancy Sign (b)** is required for `training` sessions.  

**Applicability**  
These rules apply to a training session (`training = true`) with remote attendees (`remote_attendees = true`), a presentation (`presentation = true`), and breakout groups (`breakout_groups = true`). The combination of these attributes necessitates the listed devices.  

**Unresolved Alternatives**  
- **Decorative Lights (y)** or **Background Music (x)** were not enabled, but their absence does not invalidate the setup since the task succeeded. These devices are not ruled out for other scenarios.  
- **Door Occupancy Sign (b)** could be optional for small groups, but the trajectory confirms its inclusion as part of the required setup for training.  

**Evidence**  
- **Trajectory R01** enabled `a`, `b`, `c`, `d`, `e`, and `f`, achieving a successful outcome.  
- Rewards for each enabled device (steps 1–6) confirm their inclusion as required.  
- The final `ready()` call validated the complete set.  

**Exclusions**  
- **No device** was ruled out by this single example; all enabled devices align with the attributes.  
- **Large_meeting = false** (small group) does not override the requirements for training, remote attendees, or breakout groups.
