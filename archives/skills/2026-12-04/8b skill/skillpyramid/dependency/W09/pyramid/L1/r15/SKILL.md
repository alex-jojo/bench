---
name: dependency-w09-r15
description: |
  Skill: Tuning-Station Output Dependency with Reused Core Treatment
---

### Skill: Tuning-Station Output Dependency  
**Purpose**  
Execute the core-treatment process and subsequent steps to prepare for tuning, with explicit reuse of the treated core operation.  

**When to Use**  
- When `output:treat_core` is required as a prerequisite for `form_core` or as a standalone target.  
- When executing the tuning workflow after completing core treatment and calibration.  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites for `treat_core` (if applicable).  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: core treatment required | provides: output:treat_core]  
2. **Verify `output:treat_core` availability** via inspection.  
3. **Apply `form_core` tool** to generate `output:form_core`.  
4. **Apply `calibrate_bench` tool** to generate `output:calibrate_bench`.  
5. **Apply `shape_joint` tool** to generate `output:shape_joint`.  
6. **Apply `activate_joint` tool** to generate `output:activate_joint`.  
7. **Apply `assemble_unit` tool** to generate `output:assemble_unit` (if needed).  
8. **Attempt `tune_unit` tool** using all completed outputs.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after `treat-core-operation` execution.  
- Ensure the operation is recorded in `episode_completed_operations`.  
- Validate `tune_unit` prerequisites are met before attempting execution.  

**Constraints / Guardrails**  
- Single-use: Repeating `treat_core` after success scraps the workpiece.  
- No implicit prerequisites: Assumes `treat_core` can be applied directly unless restricted by context.  
- `tune_unit` requires all prior outputs to be completed; missing steps will cause failure.  

**Output**  
- `output:treat_core` from core-treatment station  
- `output:form_core`, `output:calibrate_bench`, `output:shape_joint`, `output:activate_joint`, and `output:assemble_unit` (if applicable)  
- `output:tune_unit` (if successful)
