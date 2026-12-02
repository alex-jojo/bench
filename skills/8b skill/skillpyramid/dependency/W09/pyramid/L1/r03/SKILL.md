---
name: dependency-w09-r03
description: |
  Provisional Skill: Direct Output Activation for Local Targets with Core Treatment
---

### Provisional Skill: Direct Output Activation for Local Targets with Core Treatment  
**Supported Rules**:  
1. **Inspect Initial State**: Begin with `inspect` to confirm no prior operations or outputs exist.  
2. **Apply Target-Specific Tool**: Use the tool directly producing the required output (e.g., `[reuse skill: treat-core-operation | when: output:treat_core | provides: treated core]` for `output:treat_core`, or `activate_joint` for `output:activate_joint`).  
3. **Verify Output**: Re-inspect to confirm the output is available and the operation is recorded.  
4. **Submit via `finish_work_order`**: Finalize the task with the designated submission tool.  

**Applicability**:  
This sequence works when the target output is a direct product of a single tool (e.g., `treat_core` via `treat-core-operation` or `activate_joint`). The example demonstrates a "one-step" local order where the required output is immediately achievable.  

**Unresolved Cases**:  
- **Multiple Dependencies**: If the target requires chaining tools (e.g., `form_core` → `treat_core`), this skill does not address sequential processing.  
- **Indirect Outputs**: If the target depends on intermediate steps (e.g., `assemble_unit` requiring `shape_joint` and `form_core`), additional rules are needed.  
- **Resource Constraints**: The example used 2 work units (1 for `activate_joint` or `treat_core`, 1 for submission). This skill assumes sufficient resources; further steps may be required if work units are limited.  

**Evidence Rules Out**:  
- Repeating `treat_core` or `activate_joint` after success would scrap the workpiece (per "single-use" constraint).  
- Skipping inspection after tool application risks undetected failures (observed in the example’s 100% success via verification).  

**Preserved Alternatives**:  
- Other tools (e.g., `calibrate_bench`, `shape_joint`, `form_core`) may be valid for different targets.  
- Submission via `deliver` could be used for product orders, but this skill focuses on local targets.
