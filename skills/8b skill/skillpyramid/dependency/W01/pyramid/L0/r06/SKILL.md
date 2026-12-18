---
name: dependency-w01-r06
description: |
  Provisional Skill: Calibrated Fixture Production Workflow
---

### Provisional Skill: Calibrated Fixture Production Workflow  
**Supported Rules:**  
1. **Direct Calibration Path:** For work orders targeting `output:calibrate_bench`, calibrating the bench directly produces the required output without intermediate steps.  
2. **Inspection as Validation:** An initial `inspect` confirms no pre-existing outputs, while a post-processing `inspect` verifies the output is available.  
3. **Submission via `finish_work_order`:** Once the target output is achieved, submission using `finish_work_order` completes the task optimally.  

**Applicability:**  
This workflow applies specifically to work orders with the target `output:calibrate_bench` and starting_stock devoid of prior processing. It assumes the calibration tool is functional and no conflicting prerequisites exist.  

**Unresolved Cases:**  
- **Alternative Outputs:** If other outputs (e.g., `form_core`) are present in starting_stock, this workflow may fail unless explicitly accounted for.  
- **Tool Failures:** If `calibrate_bench` fails, the evidence does not address recovery steps (e.g., retries, repairs).  
- **Parallel Operations:** The sequence assumes linear processing; concurrent tool usage is untested.  

**Evidence Rules Out:**  
- Replacing `calibrate_bench` with other tools (e.g., `shape_joint`) would fail to meet the target output.  
- Omitting the final `finish_work_order` step would leave the workpiece unsubmitted, violating the task’s acceptance rule.  

**Example Context:**  
The trajectory demonstrates that executing `calibrate_bench` after an initial inspection directly yields the required output, validated by subsequent inspection and submission. This sequence uses 4 calls (2 inspections, 1 calibration, 1 submission) but achieves the goal with minimal resource expenditure.  

**Note:** This skill is provisional and applies only to the observed conditions. Generalization requires further validation.
