---
name: multi-select-mr11-r15
description: |
  Skill: Device Requirements for Training with Remote Attendees and Presentation
---

### Skill: Device Requirements for Training with Remote Attendees and Presentation

**Supported Rules:**  
- **[reuse skill: device-enablement-by-attribute | when: training=true, remote_attendees=true, presentation=true, large_meeting=true, breakout_groups=false | provides: b, c, d, a, e]**  

**Applicability:**  
These rules apply to a training session (training=true) with a large group (large_meeting=true), remote attendees (remote_attendees=true), and a presentation (presentation=true), where attendees stay together (breakout_groups=false).  

**Unresolved Alternatives:**  
- **Shared whiteboard link (f)** is excluded due to evidence of being unnecessary in this configuration.  
- **Decorative lights (y)** or **background music (x)** are not addressed, as they were not enabled or tested.  

**Evidence:**  
- The final on-list included **f**, leading to a failed booking, indicating **f** was not part of the required set.  
- The trajectory’s success depends on excluding **f** and including **b, c, d, a, e**.  

**Limitations:**  
This example does not establish a universal rule for **f**. Its exclusion here may depend on breakout_groups or other unobserved attributes.
