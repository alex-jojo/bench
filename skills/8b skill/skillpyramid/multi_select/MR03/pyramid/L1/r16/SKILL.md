---
name: multi-select-mr03-r16
description: |
  Skill: Device Configuration for Training with Presentation and Large Group
---

### Skill: Device Configuration for Training with Presentation and Large Group

**Supported Rules:**  
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting = true and training = true | provides: attribute-driven device enablement]

**Applicability:**  
This rule set applies when:  
- `large_meeting = true`,  
- `training = true`,  
- `presentation = true`,  
- `remote_attendees = false`,  
- `breakout_groups = false`.  

**Unresolved Alternatives:**  
- **Video conferencing terminal (d)** is enabled despite `remote_attendees = false`. This could reflect an untested policy requirement for training sessions, or a misalignment between the system’s logic and user expectations. The evidence from trajectory **R16** confirms its inclusion as part of the successful setup, but its necessity in this context remains ambiguous.  

**Citations:**  
- Trajectory **R16** enables devices **a, b, c, d, e** with rewards for each step, culminating in a successful `ready()` call.  
- The initial request explicitly states `training = true`, `presentation = true`, and `large_meeting = true`, aligning with the enabled devices.  
- **Video conferencing terminal (d)** is included despite `remote_attendees = false`, suggesting a policy deviation from typical expectations.
