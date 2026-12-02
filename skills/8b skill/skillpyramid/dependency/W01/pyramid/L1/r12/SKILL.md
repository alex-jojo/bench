---
name: dependency-w01-r12
description: |
  Skill: Shaped Joint Production Dependency with Reuse
---

### Skill: Shaped Joint Production Dependency with Reuse  
**Purpose**  
Produce `output:shape_joint` by ensuring all prerequisites are met, including reusing the direct single-output processing capability for required steps.  

**When to Use**  
- Target requires `output:shape_joint` with prerequisites `calibrate_bench`, `form_core`, and `activate_joint`  
- `output:treat_core` is pre-validated in starting stock  
- No prerequisites are missing from available_outputs  

**Inputs / Expected Context**  
- `output:calibrate_bench` (calibrated fixture)  
- `output:form_core` (formed core)  
- `output:activate_joint` (activated joint)  
- `output:treat_core` present in starting stock  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: target requires single-output with no prerequisites | provides: direct tool execution for single-output targets]  
   - Execute `activate_joint` via direct-single-output-processing  
2. Confirm `output:calibrate_bench` and `output:form_core` are available  
3. Execute `shape_joint` using the joint-shaping station  
4. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:shape_joint` appears in `available_outputs`  
- Ensure all prerequisites (`calibrate_bench`, `form_core`, `activate_joint`) are completed  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Requires `output:treat_core` to be in starting stock  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows outside of specified dependencies  
- Relies on `direct-single-output-processing` for prerequisite execution  

**Output**  
- `output:shape_joint` produced by the joint-shaping station
