---
name: multi-select-mr01-r09
description: |
  Skill: Device Requirements for Training with Remote Attendees and Presentation
---

### Skill: Device Requirements for Training with Remote Attendees and Presentation  
**Supported Rules:**  
- **Main Lighting (a):** [reuse skill: main-lighting | when: training = true and remote_attendees = true and presentation = true | provides: Main Lighting (a)]  
- **Projector (c):** Required for a presentation (`presentation = true`).  
- **Video conferencing terminal (d):** Required for remote attendees (`remote_attendees = true`).  
- **Lectern amplification (e):** [reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  

**Applicability:**  
This rule set applies to training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and a presentation (`presentation = true`), where attendees stay together as one group (`breakout_groups = false`).  

**Unresolved Alternatives:**  
- **Door occupancy sign (b):** May be required for safety or logistics, but the evidence does not confirm this.  
- **Background music (x):** Not required; enabled but unrewarded.  

**Evidence:**  
- Enabled `c`, `d`, and `e` received rewards (steps 2, 5, 6).  
- Enabled `x`, `b` (if attempted) would receive no reward.  
- The final on-list must exclude non-required devices (`b`, `x`).  

**Caveats:**  
This example does not establish a universal rule. Always validate against the policy and attributes.  

**Trajectory Reference:**  
- Step 1: [reuse skill: main-lighting] (reward 1) → confirmed as required.  
- Step 2: `c` (reward 1) → confirmed as required.  
- Step 5: `d` (reward 1) → confirmed as required.  
- Step 6: [reuse skill: lectern-amplification-for-training] (reward 1) → confirmed as required.
