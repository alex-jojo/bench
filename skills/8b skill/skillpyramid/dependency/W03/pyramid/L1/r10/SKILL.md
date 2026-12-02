---
name: product-luma-assembly
description: |
  Assemble product-luma using direct tool execution for core steps
---

### Skill: Product-Luma Assembly Workflow with Direct Tool Execution  
**Supported Rules**:  
- **Core Preparation**: The formed core (`form_core`) and treated core (`treat_core`) are prerequisites, as they are already present in starting stock.  
- **Joint Activation & Shaping**: `activate_joint` and `shape_joint` must precede assembly, as their outputs (`output:activate_joint`, `output:shape_joint`) are available in the final outputs.  
- **Assembly**: `assemble_unit` is required to produce the assembly-station output, which is critical for product-luma acceptance.  
- **Submission**: `finish_work_order` is the correct tool for submitting the final product, as it aligns with the target "produce one qualified product-luma."  

**Observations**:  
- The trajectory successfully completes the task in 4 calls, using `activate_joint`, `shape_joint`, `assemble_unit`, and `finish_work_order`.  
- The starting stock included `form_core` and `treat_core`, which were not reprocessed, indicating they are not required for assembly.  
- The submission via `finish_work_order` confirms the product meets the acceptance rule, as the terminal state shows `task_success` and `correct_submission`.  

**Unresolved Cases**:  
- **Calibration Requirement**: The `calibrate_bench` tool is not used here, but its output (`calibrate_bench`) is not explicitly ruled out as a dependency. The evidence does not confirm whether calibration is always necessary or optional.  
- **Alternative Sequencing**: Steps like `tune_unit` or `package_unit` are not used, but their absence does not invalidate their potential role in other scenarios. The current evidence does not establish if these steps are redundant or conditional.  

**Key Constraint**:  
This workflow is valid for this instance, but a single example cannot confirm universal applicability. Other configurations may require additional steps (e.g., calibration) or omit some (e.g., packaging), depending on unobserved rules.

## Workflow
1. [reuse skill: direct-tool-execution | when: activate_joint | provides: output:activate_joint]  
2. [reuse skill: direct-tool-execution | when: shape_joint | provides: output:shape_joint]  
3. [reuse skill: direct-tool-execution | when: assemble_unit | provides: output:assemble_unit]  
4. Run `finish_work_order` to submit the final product-luma.  

## Verification
- Confirm `output:activate_joint`, `output:shape_joint`, and `output:assemble_unit` are available in `available_outputs`.  
- Validate `task_success` and `correct_submission` via inspection after submission.  

## Constraints / Guardrails
- Direct tool execution steps must be used in sequence as specified.  
- `form_core` and `treat_core` from starting stock are not reprocessed.  
- `calibrate_bench` is not required in this workflow but may be optional in other configurations.
