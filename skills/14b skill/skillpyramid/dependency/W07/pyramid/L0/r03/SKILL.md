---
name: dependency-w07-r03
description: |
  Provisional Skill: Direct Joint Activation for Target Output
---

### Provisional Skill: Direct Joint Activation for Target Output

**Established Rules**:  
- When the target is to produce `output:activate_joint` and no prior processing is required (as indicated by `starting_stock` having no listed operations), the `activate_joint` tool alone suffices to meet the target.  
- Inspection after activation confirms the output is available, enabling submission via `finish_work_order` without additional steps.  

**Applicability**:  
- This applies to work orders where the target is `output:activate_joint` and no prerequisites (e.g., shaped joints, calibrated fixtures) are mandated by the acceptance rules.  

**Untested Possibilities**:  
- Whether `activate_joint` depends on implicit prerequisites (e.g., fixture calibration) in other scenarios.  
- Whether alternative sequences (e.g., shaping then activating) could also succeed.  

**Evidence-Ruled-Out Cases**:  
- The need for intermediate steps like `shape_joint` or `calibrate_bench` in this specific instance, as their absence did not prevent success.  

**Unresolved Cases**:  
- Generalization beyond this single example (e.g., if prior steps were required in other configurations).  

**Preserved Alternatives**:  
- Other trajectories might require additional processing (e.g., core treatment or assembly) for different targets, but this case does not confirm or refute those dependencies.
