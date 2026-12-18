---
name: dependency-w08-r03
description: |
  Provisional Skill: Direct Activation for Joint Output
---

### Provisional Skill: Direct Activation for Joint Output  
**Supported Rules**:  
- If the target is `output:activate_joint`, directly use the `activate_joint` tool to produce it.  
- Submit via `finish_work_order` once the output is available.  
- No intermediate steps (e.g., calibration, core-forming, or assembly) are required for this specific target.  

**Observations**:  
- The trajectory confirms `activate_joint` generates the required output without prerequisites.  
- Inspection after activation verifies the output is available.  
- Submission via `finish_work_order` succeeds, ruling out the need for additional processing.  

**Unresolved Cases**:  
- If the target required downstream steps (e.g., packaging or tuning), this approach would fail. However, the evidence does not test such scenarios.  
- Alternative tools (e.g., `shape_joint`, `treat_core`) are irrelevant here but could be necessary for different targets.  

**Applicability**:  
Valid only for work orders explicitly targeting `output:activate_joint`. Other targets may require additional processing steps not observed in this case.
