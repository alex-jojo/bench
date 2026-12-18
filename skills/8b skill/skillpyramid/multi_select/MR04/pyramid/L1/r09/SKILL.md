---
name: device-requirements-training-remote-presentation
description: |
  Skill for training sessions with remote attendees and large groups, delegating main lighting activation to a shared skill
---

### Skill: Device Requirements for Training with Remote Attendees and Large Groups  
**Supported Rules:**  
1. **Video conferencing terminal (d)** is required when **remote_attendees** is true (confirmed by reward 1 in step 1).  
2. [reuse skill: main-lighting-enabling | when: unconditional enablement | provides: baseline lighting] (enabled in step 2 with reward 1).  
3. **Door occupancy sign (b)** is required for large groups (enabled in step 4 with reward 1).  
4. **Lectern amplification (e)** is required for training sessions (enabled in step 6 with reward 1).  

**Excluded Devices:**  
- **Shared whiteboard link (f)** and **Background music (x)** were enabled but not rewarded (step 5 and 3, respectively). The evidence rules out their necessity for this configuration.  

**Unresolved Alternatives:**  
- **Background music (x)** might be optional in some contexts, but the trajectory’s reward of 0 suggests it is not required here.  
- **Shared whiteboard link (f)** could be relevant for collaboration, but the evidence does not confirm its necessity for this specific training setup.  

**Citation:**  
- Trajectory R09’s steps 1–6 and outcome confirm that enabling **d, a, b, e** aligns with the attributes (training, large_meeting, remote_attendees). The failure arises from including **f** and **x**, which are not supported by the policy or request.  

**Applicability:**  
This rule set applies to training sessions with remote attendees and large groups. It does not apply to smaller groups, non-training sessions, or scenarios without remote participation.
