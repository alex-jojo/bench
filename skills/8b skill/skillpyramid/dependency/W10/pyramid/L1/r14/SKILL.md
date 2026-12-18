---
name: dependency-w10-r14
description: |
  Ensures calibration precedes all processing steps by reusing direct tool execution when prerequisites are met
---

### Provisional Skill: Calibration Precedence and Prerequisite Dependencies

**Supported Rules:**  
1. **Calibration as a Prerequisite:** The `calibrate_bench` tool must be executed before other processing steps to avoid missing processing prerequisites.  
2. **Dependency Chain:** The `calibrate_bench` output (`output:calibrate_bench`) is a required input for subsequent operations in the workflow.  

**Workflow**  
1. [reuse skill: execute-tool-directly | when: calibrate_bench prerequisite is confirmed | provides: direct calibration execution]  
2. Verify `output:calibrate_bench` is listed in available_outputs.  
3. Proceed to subsequent operations only after calibration is confirmed.  

**Verification**  
Check that `output:calibrate_bench` is listed in available_outputs after execution.  

**Constraints / Guardrails**  
- The `calibrate_bench` prerequisite must be present in starting_stock; otherwise, this operation is invalid.  
- This operation cannot be used if the tool's execution requires additional steps or prerequisites beyond the starting_stock.  
- Calibration must precede all downstream operations to satisfy implicit dependencies.  

**Output**  
The `output:calibrate_bench` produced by the calibration tool.
