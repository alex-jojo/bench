---
name: multi-select-mr01-r11
description: |
  Skill: Device Enablement Rules for Training with Remote Attendees with Reuse
---

### Skill: Device Enablement Rules for Training with Remote Attendees with Reuse

**Supported Rules:**
1. **Video Conferencing Terminal (d)** is required when **remote_attendees** is true **and** **training** is true.  
   - *Evidence*: Enabled in the trajectory (rewarded) for a request with both attributes true.  
   - *Applicability*: Directly tied to the combination of remote participation and training.  

2. [reuse skill: lectern-amplification-for-training | when: training = true | provides: audio support]  
   - *Evidence*: Enabled in the trajectory (rewarded) for a training session.  
   - *Applicability*: Training sessions may require amplification for audio clarity, even without a presentation.  

3. **Door Occupancy Sign (b)** is required when **remote_attendees** is true.  
   - *Evidence*: Enabled in the trajectory (rewarded) for a request with remote attendees.  
   - *Applicability*: Indicates room usage for remote participants, aligning with the presence of remote attendees.  

**Unresolved Alternatives:**  
- **Main Lighting (a)** could be required for **small groups** (as per the request), but the trajectory’s reward supports its necessity for **training** sessions regardless of group size.  

**Citation:**  
Trajectory `R11` confirms the inclusion of `d`, `a`, and `b` for the given attributes. The terminal success validates these rules, while alternative explanations (e.g., lighting for small groups) are preserved as unresolved.
