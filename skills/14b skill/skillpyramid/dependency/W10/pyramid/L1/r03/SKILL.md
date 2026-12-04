---
name: dependency-w10-r03
description: |
  Provisional Skill: Direct Joint Activation for Target Output
---

### Provisional Skill: Direct Joint Activation for Target Output

**Supported Rule**:  
To produce the `output:activate_joint` target, the `activate_joint` tool must be executed directly. This action generates the required output in a single step, as observed in the trajectory where no intermediate steps (e.g., shaping or treating) were required.

**Applicability**:  
This rule applies when the target is explicitly `output:activate_joint` and no additional dependencies (e.g., calibrated fixtures, formed cores) are specified in the work order. The trajectory confirms that the tool can be used immediately on the starting stock.

**Unresolved Cases**:  
- **Untested Possibility**: Could `activate_joint` require prerequisites like `calibrate_bench` or `shape_joint` in other scenarios? The evidence here does not rule this out, but the example shows it is unnecessary in this case.  
- **Alternative Explanations**: The absence of other steps may reflect a simplified task; more complex workflows might involve additional dependencies not observed here.  

**Observations**:  
- The `activate_joint` tool produced the target output directly (Step 2).  
- Inspection confirmed the output’s availability (Step 3).  
- Submission via `finish_work_order` succeeded (Step 4).  

**Evidence Rules Out**:  
- The need for intermediate steps (e.g., `shape_joint`, `treat_core`) in this specific instance.  
- The possibility of submission failure when the target output is present.  

**Preserved Alternatives**:  
Other trajectories might require calibration or assembly steps, but this case does not confirm or refute those possibilities.

[reuse skill: core-formation-and-assembly-prerequisites | when: downstream workflows require `output:form_core` and `output:assemble_unit` | provides: foundational core and assembly outputs]
