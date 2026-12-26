---
name: dependency-w03-r03
description: |
  Direct Activation for Target Output with Prerequisite Validation via Shared Step
---

### Direct Activation for Target Output with Prerequisite Validation via Shared Step  
**Rule Supported**: When the target is to produce `output:activate_joint`, the `activate_joint` tool alone suffices after validating prerequisites through a shared validation step.

**Observations**:  
- Initial inspection confirmed no prior outputs (`available_outputs: []`).  
- [reuse skill: prerequisite-validation-for-processing-steps | when: before executing activate_joint | provides: prerequisite validation confirmation]  
- Running `activate_joint` directly generated the required output (`available_outputs: ["output:activate_joint"]`).  
- Submission via `finish_work_order` succeeded, confirming the target was met.  

**Untested Possibilities**:  
- Whether intermediate steps (e.g., `shape_joint`, `calibrate_bench`) could also enable `activate_joint` (untested, as they were not used here).  

**Evidence-Ruled-Out Cases**:  
- No need for core-forming (`form_core`), packaging (`package_unit`), or assembly (`assemble_unit`) steps in this specific case.  

**Alternative Explanations**:  
- The starting stock may lack prerequisites for other tools, making `activate_joint` the only viable path here.  
- Other trajectories might require additional steps if the starting stock or target differs.  

**Applicability**:  
This rule applies when the target is `output:activate_joint` and no prior processing is required. Independent operations (e.g., calibration) are not necessary unless explicitly mandated by the acceptance rules.

## Purpose
Execute `activate_joint` directly after validating prerequisites using a shared validation step to avoid irreversible workpiece scrapping.

## When to Use
When the target output is `output:activate_joint` and no prior processing steps are required, with validation of prerequisites handled by the shared `prerequisite-validation-for-processing-steps` skill.

## Inputs / Expected Context
- Current `available_outputs` list (initially empty)
- Target processing step `activate_joint` with no input requirements
- Starting_stock contents (must lack prerequisites for other tools)
- Episode-completed operations history (must show no prior steps)

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing activate_joint | provides: prerequisite validation confirmation]
2. Confirm validation output indicates all prerequisites are satisfied
3. Execute `activate_joint` tool to generate `output:activate_joint`
4. Submit via `finish_work_order` to confirm target completion

## Verification
Check that `available_outputs` contains `output:activate_joint` after executing `activate_joint`, confirming successful validation and processing.

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- Prerequisite validation must be explicitly confirmed before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding
- Shared validation step must be invoked explicitly for all processing steps

## Output
Target output `output:activate_joint` generated successfully after prerequisite validation
