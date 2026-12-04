---
name: dependency-w09-r04
description: |
  Provisional Skill: **Shape Joint Directly When Activated Joint Is Present**
---

### Provisional Skill: **Shape Joint Directly When Activated Joint Is Present**

**Supported Rules**  
- If the `output:activate_joint` is available in starting stock, the `shape_joint` tool suffices to produce the required `output:shape_joint` (observed in steps 2–4).  
- Inspection confirms available outputs and completed operations, enabling direct submission after shaping (step 3).  
- Submission via `finish_work_order` is valid when the target output (`output:shape_joint`) is present (step 4).  

**Applicability**  
- This rule applies when the starting stock includes `output:activate_joint` and no additional dependencies (e.g., calibration, core treatment) are required.  
- Independent operations (e.g., `calibrate_bench`, `treat_core`) are irrelevant here but may be necessary in other contexts.  

**Unresolved Cases**  
- **Untested Possibility**: Could `shape_joint` require prerequisites not mentioned here (e.g., `calibrate_bench`)?  
- **Evidence-Ruled-Out**: No need for `form_core`, `assemble_unit`, or `package_unit` in this case, as they are unrelated to the shaped joint target.  

**Alternatives Preserved**  
- A single example cannot confirm whether `shape_joint` always bypasses intermediate steps or if other configurations (e.g., missing `activate_joint`) require additional processing.
