---
name: dependency-w03-r20
description: |
  Ensure delivery readiness by completing required outputs and using correct submission tool
---

### Delivery Preparation
**Purpose**  
Verify all required outputs are completed and apply the appropriate submission tool for delivery acceptance.

**When to Use**  
For product delivery tasks requiring validation of outputs and correct submission method.

**Inputs / Expected Context**  
- Completed outputs from core treatment, core forming, joint shaping, calibration, tuning, and assembly  
- Available submission tools (e.g., `finish_work_order`)  
- No unprocessed prerequisites like `package_unit`  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core | provides: treated core]  
2. [reuse skill: direct-tool-execution | when: form_core | provides: formed core]  
3. [reuse skill: direct-tool-execution | when: shape_joint | provides: shaped joint]  
4. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture]  
5. [reuse skill: direct-tool-execution | when: tune_unit | provides: tuned unit]  
6. [reuse skill: direct-tool-execution | when: assemble_unit | provides: assembled unit]  
7. Verify all outputs are available via inspection  
8. Use `finish_work_order` for local/product targets instead of `deliver`  

**Verification**  
Confirm `available_outputs` includes all required outputs and submission tool success.  

**Constraints / Guardrails**  
- Requires all core processing steps to be completed  
- Must use `finish_work_order` for target acceptance  
- Missing `package_unit` may cause submission rejection  

**Output**  
Delivered product meeting acceptance rules through validated outputs and correct submission
