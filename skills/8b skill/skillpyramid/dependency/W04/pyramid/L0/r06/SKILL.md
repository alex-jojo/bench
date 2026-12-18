---
name: dependency-w04-r06
description: |
  Provisional Skill: Calibrated Fixture Production via Direct Calibration
---

### Provisional Skill: Calibrated Fixture Production via Direct Calibration  
**Supported Rules**:  
- **Direct Calibration Rule**: For a work order requiring `output:calibrate_bench` (calibrated fixture output), the `calibrate_bench` tool can be executed directly without prior processing steps, as no dependencies are required for this output.  
- **Submission Rule**: Once `output:calibrate_bench` is produced, the `finish_work_order` tool is valid for submission, as the target is a local order requiring the named output.  

**Applicability**:  
This rule applies to work orders with a target of `output:calibrate_bench` and starting_stock with no prior operations. It is not generalizable to other outputs (e.g., `form_core` or `assemble_unit`), which may require additional steps.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not rule out scenarios where `calibrate_bench` might depend on other tools (e.g., `shape_joint` or `form_core`) in different configurations.  
- **Resource Constraints**: The example uses 1 work unit, but the skill does not account for cases where resource limits (e.g., `work_units` < 1) might prevent execution.  

**Observations**:  
- The trajectory confirms that `calibrate_bench` produces the required output without prerequisites.  
- The use of `finish_work_order` after inspection validates the output, aligning with the local order’s acceptance rule.  
- No other tools were executed, ruling out indirect pathways for this specific target.  

**Caveats**:  
This example does not establish an "always" rule for direct calibration. Other instances may require additional steps, and this skill must be applied cautiously in new contexts.
