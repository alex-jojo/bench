---
name: dependency-w05-r12
description: |
  Provisional Skill: Shaped Joint Production Dependency with Reused Core Treatment
---

### Provisional Skill: Shaped Joint Production Dependency  
**Supported Rules**:  
- To produce `output:shape_joint`, the following must be completed:  
  1. [reuse skill: treat-core-formation | when: treat_core required | provides: treated core]  
  2. `form_core` (to generate the formed core).  
  3. `calibrate_bench` (to ensure fixture calibration).  

**Applicability**:  
This rule applies to work orders targeting `output:shape_joint` where `treat_core` is pre-existing. It assumes the `shape_joint` tool depends on the combination of `form_core`, `calibrate_bench`, and `treat_core`.  

**Unresolved Cases**:  
- **Untested Possibility**: The `shape_joint` tool might require additional inputs (e.g., `activate_joint` or `assemble_unit`) not accounted for in this trajectory.  
- **Alternative Explanation**: The failure could stem from an unobserved dependency in the fixed acceptance rules (e.g., a missing intermediate step or resource constraint).  

**Observations**:  
- The trajectory confirms `form_core` and `calibrate_bench` are completed, but `shape_joint` fails despite `treat_core` being present.  
- The terminal cause (`missing_processing_prerequisite`) rules out incomplete execution of the listed steps as the sole failure factor.  

**Caveat**: A single failure does not establish an "always" rule. Further evidence is needed to confirm if additional prerequisites or step ordering are required.
