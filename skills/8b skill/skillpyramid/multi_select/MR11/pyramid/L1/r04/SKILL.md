---
name: multi-select-mr11-r04
description: |
  Skill for small group meetings with remote attendees and presentations, reusing device enablement logic
---

**Skill: Provisional Device Requirements for Small Group Meetings with Remote Attendees and Presentations**

**Established Rules:**  
1. **[reuse skill: device-enablement-by-attribute | when: small group meeting | provides: attribute-based device activation]**  
   - Delegates device enablement to the canonical attribute-based system  
   - Maintains specificity for small group (`large_meeting = false`) configurations  

**Applicability:**  
- Applies to **small groups** (`large_meeting = false`) with **remote attendees** (`remote_attendees = true`) and **presentations** (`presentation = true`).  
- Retains task-specific logic for non-attribute-based requirements (e.g., default lighting).  

**Unresolved Alternatives:**  
- **Main lighting (a)** and **door occupancy sign (b)** may still require universal enablement for small groups.  
- Policy deviations (e.g., optional devices for remote attendees) remain possible.  

**Evidence:**  
- Trajectory `R04` confirms success with devices `a`, `b`, `c`, and `d` enabled.  
- Rewards for enabling `c` and `d` align with their attributes.  

**Limitations:**  
- A single example cannot establish universal rules for `a` and `b`.  
- Policy deviations remain possible without further data.  

**Citation:**  
- Trajectory `R04` (steps 1–5, outcome `task_success = true`).
