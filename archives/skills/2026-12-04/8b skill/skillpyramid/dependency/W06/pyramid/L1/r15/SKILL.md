---
name: dependency-w06-r15
description: |
  Provisional Skill: Calibrate Bench Prerequisites with Joint Shaping
---

### Provisional Skill: Calibrate Bench Prerequisites with Joint Shaping  
**Supported Rules**:  
- The `calibrate_bench` tool requires specific unobserved prerequisites to succeed, including a shaped joint output.  
- The sequence `treat_core → form_core → activate_joint → [reuse shape-joint] → calibrate_bench` now includes the missing prerequisite.  

**Observations**:  
- Steps `treat_core`, `form_core`, and `activate_joint` completed successfully, producing their respective outputs.  
- The `shape_joint` operation is now explicitly required before `calibrate_bench`, resolving the prior "missing_processing_prerequisite" failure.  

### Purpose
Produce the calibrated fixture output by ensuring all prerequisites, including joint shaping, are met.  

### When to Use
When the target output is `output:calibrate_bench` and the following outputs are available: `output:treat_core`, `output:form_core`, `output:activate_joint`.  

### Inputs / Expected Context
- `output:treat_core` from prior processing.  
- `output:form_core` from prior processing.  
- `output:activate_joint` from prior processing.  

### Workflow
1. [reuse skill: reuse-shape-joint | when: output:activate_joint is available | provides: output:shape_joint]  
2. Execute the `calibrate_bench` tool to generate `output:calibrate_bench`.  

### Verification
Check that `output:shape_joint` and `output:calibrate_bench` are available in `available_outputs`.  

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.  
- Requires `output:activate_joint` to be present in starting_stock.  
- `shape_joint` must be executed before `calibrate_bench` to satisfy prerequisites.  

### Output
- `output:calibrate_bench` produced by the fixture calibration station.
