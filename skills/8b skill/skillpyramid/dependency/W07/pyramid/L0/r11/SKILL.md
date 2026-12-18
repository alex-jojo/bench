---
name: dependency-w07-r11
description: |
  Provisional Skill: Forming the Core Requires Shaped Joint and Calibration
---

### Provisional Skill: Forming the Core Requires Shaped Joint and Calibration  
**Supported Rules**:  
- **Form_core** requires the **shaped_joint** output as a prerequisite.  
- **Form_core** may also require the **calibrate_bench** output (calibrated fixture) to meet acceptance rules.  

**Observations**:  
1. The **shape_joint** step succeeded, producing **output:shape_joint**.  
2. The **form_core** step failed with a **"missing_processing_prerequisite"** error, indicating unmet requirements.  
3. The **calibrate_bench** step was not executed, and its output (**output:calibrate_bench**) was absent from available_outputs.  

**Unresolved Cases**:  
- The **form_core** tool’s explicit prerequisites are not fully documented (only outputs are listed).  
- While **shaped_joint** was present, the failure suggests additional unobserved dependencies (e.g., calibration).  

**Alternative Explanations**:  
- The **form_core** might require **treat_core** or **assemble_unit** outputs, which were not tested in this trajectory.  
- The **calibrate_bench** output could be a hidden prerequisite for **form_core**, but this was not confirmed.  

**Applicability**:  
This skill applies to workflows where **form_core** is the target, but **calibrate_bench** or other steps may be required. The evidence rules out **form_core** being completed solely with **shaped_joint**.  

**Citation**:  
The trajectory shows **form_core** failed after **shape_joint** succeeded, with no **calibrate_bench** output available. This rules out **shaped_joint** alone as sufficient, but does not confirm or deny other dependencies.
