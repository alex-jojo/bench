---
name: dependency-w03-r03
description: |
  Provisional Skill: Direct Activation for Joint Output
---

### Provisional Skill: Direct Activation for Joint Output  
**Supported Rule**: When the target is `output:activate_joint`, directly use the `activate_joint` tool after initial inspection to generate the required output. Subsequent inspection confirms completion, followed by submission via `finish_work_order`.  

**Applicability**:  
- **Observed Validity**: The trajectory confirms that `activate_joint` produces the target output without requiring intermediate steps (e.g., calibration, core-forming).  
- **Resource Efficiency**: Achieved the goal in 2 calls (inspect + activate_joint + inspect + submit), aligning with the minimum total calls (2) despite actual calls (4) due to mandatory inspection steps.  

**Unresolved Cases**:  
- **Untested Possibility**: If the target required additional steps (e.g., assembly or packaging), this rule would not apply. The evidence does not address dependencies beyond the direct activation path.  
- **Alternative Explanation**: The absence of other outputs in `available_outputs` after activation suggests no competing processes, but this assumes no hidden prerequisites for `activate_joint`.  

**Excluded Scenarios**:  
- **Rule Out**: Steps like `calibrate_bench` or `form_core` are irrelevant here, as the trajectory did not attempt them. Their inclusion would unnecessarily increase calls.  
- **Rule Out**: Repeating `activate_joint` after success is invalid (per "single-use" constraint), but this case did not test such a failure.  

**Key Constraint**: This skill assumes the target is explicitly `output:activate_joint`. For other outputs, additional processing steps may be required.
