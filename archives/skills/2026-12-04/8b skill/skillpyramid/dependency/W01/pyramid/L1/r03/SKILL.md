---
name: dependency-w01-r03
description: |
  Execute activate_joint via shared single-output processing pattern
---

### Direct Joint Activation
**Purpose**  
Trigger the activate_joint tool through the shared single-output processing pattern for direct production of output:activate_joint.

**When to Use**  
- Target requires `output:activate_joint`  
- No prerequisites listed in acceptance rule  
- Starting stock contains no processed outputs  

**Inputs / Expected Context**  
- Explicit target output: `output:activate_joint`  
- Dedicated tool `activate_joint` available  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: target is activate_joint | provides: activate_joint output]  
2. Inspect to confirm `output:activate_joint` appears in `available_outputs`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:activate_joint` in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for single-output targets  
- Fails if prerequisites are missing or multiple outputs are required  
- Specifically for `output:activate_joint` target  
- Delegates to canonical `direct-single-output-processing` skill
