---
name: dependency-w02-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To produce the calibrated fixture output, first inspect the workpiece to confirm no prior processing has occurred. Then, execute the `calibrate_bench` tool to generate `output:calibrate_bench`. Verify the output via inspection, then submit using `finish_work_order` to complete the work order.  

**Observed Conditions:**  
- The `calibrate_bench` tool directly produces the required output (`output:calibrate_bench`).  
- Inspection confirms the output is available after calibration.  
- The `finish_work_order` tool is the correct submission method for this target.  

**Tested vs. Untested:**  
- **Tested:** Calibration is the only pathway to `output:calibrate_bench` (no other tool produces this output).  
- **Untested:** Alternative methods (e.g., combining other tools) are not ruled out, but the trajectory confirms calibration suffices.  

**Alternative Explanations:**  
- The `inspect` step could theoretically detect other outputs, but no other outputs are required for this target.  
- The `finish_work_order` submission is legally valid here, as the target is met.  

**Rules Preserved:**  
- Only required processing (`calibrate_bench`) is performed.  
- Inspection is used to validate output availability before submission.  
- Submission ends the order once the target is achieved.
