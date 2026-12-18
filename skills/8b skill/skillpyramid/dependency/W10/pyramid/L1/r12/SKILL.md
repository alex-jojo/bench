---
name: dependency-w10-r12
description: |
  Provisional Skill: `shape_joint_requires_prerequisites`
---

### Provisional Skill: `shape_joint_requires_prerequisites`

**Supported Rules:**  
To produce `output:shape_joint`, the following prerequisites must be fulfilled:  
1. **Calibration**: `output:calibrate_bench` must be completed (fixture calibration).  
2. **Activation**: `output:activate_joint` must be completed (joint activation).  
3. **Core Treatment**: `output:treat_core` must be present (already in starting_stock).  

**Applicability:**  
This rule applies to work orders targeting `output:shape_joint` where the starting stock includes `output:treat_core` but lacks calibration or activation steps. The failure in the trajectory confirms that missing these prerequisites invalidates the `shape_joint` process.  

**Unresolved Cases:**  
- **Untested Possibility**: Could `output:assemble_unit` or `output:form_core` act as implicit prerequisites for `shape_joint`? The trajectory’s failure does not rule this out, as the attempted step lacked multiple potential dependencies.  
- **Alternative Explanation**: The failure might stem from an unobserved interaction between `output:assemble_unit` and `output:form_core` (e.g., assembly requiring core alignment).  

**Observations:**  
- The trajectory failed at `shape_joint` due to `missing_processing_prerequisite`, confirming that prerequisites beyond `treat_core` are required.  
- `output:calibrate_bench` and `output:activate_joint` were not executed, leaving their necessity unverified but strongly implied by the failure.  

**Action Guidance:**  
Prioritize completing `calibrate_bench` and `activate_joint` before attempting `shape_joint` to avoid premature failure. Verify if additional steps (e.g., `assemble_unit`) are required based on context.

[reuse skill: execute-tool-directly | when: output:calibrate_bench and output:activate_joint are completed and output:treat_core is present in starting_stock | provides: direct execution of shape_joint]
