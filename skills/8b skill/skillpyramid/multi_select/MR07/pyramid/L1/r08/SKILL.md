---
name: device-requirements-training
description: |
  Skill for configuring devices in training sessions by reusing attribute-to-device mappings
---

### Skill: Device Requirements for Training Sessions

**Supported Rules**  
[reuse skill: attribute-to-device-mappings | when: training = true | provides: device mappings]

**Key Constraints**  
- Training (`training = true`) triggers the attribute-to-device-mappings skill to determine device requirements.  
- The final setup includes all required devices as defined by the mappings, confirming success (task_success = true).  

**Citations**  
- Trajectory IDs: R08 (steps 1–7).  
- Observations: Rewards for `a`, `d`, `f`, `e`, `c` (steps 1–6) and terminal success (step 7).
