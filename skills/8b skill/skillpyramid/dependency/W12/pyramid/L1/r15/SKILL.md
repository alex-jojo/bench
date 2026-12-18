---
name: dependency-w12-r15
description: |
  Skill: Tuning-Station Output Dependency with Direct Tool Application
---

### Skill: Tuning-Station Output Dependency with Direct Tool Application  
**Supported Rules:**  
- The `tune_unit` tool requires all outputs from prior steps (`assemble_unit`, `shape_joint`, `form_core`, `treat_core`, and `activate_joint`) to be completed.  
- A missing prerequisite in the `tune_unit` step (observed as "missing_processing_prerequisite") invalidates the workpiece, even if all listed outputs are available.  

**Observations:**  
- Steps 1–5 successfully produced `output:treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint`.  
- Step 6 attempted `tune_unit` but failed due to a prerequisite error, leading to a scrapped workpiece.  

**Unresolved Cases:**  
- The failure suggests an untested dependency for `tune_unit` not explicitly stated in tool descriptions (e.g., sequence constraints or hidden inputs).  
- The evidence rules out a missing input (all required outputs were available), but confirms an irreparable failure during `tune_unit` execution.  

**Alternative Explanations:**  
- The `tune_unit` might require an intermediate step (e.g., calibration or packaging) not observed in the trajectory.  
- The error could stem from a resource constraint (e.g., insufficient work units) during `tune_unit` execution, though the remaining work units (18) appear sufficient.  

**Applicability:**  
Use this skill when targeting `output:tune_unit` to ensure all listed outputs are completed and verify for unobserved dependencies before invoking the tool.

## Purpose
Invoke the `tune_unit` tool after verifying all prerequisite outputs are completed, using a direct tool application pattern.

## When to Use
- Target deliverable requires `output:tune_unit`  
- All prerequisite outputs (`assemble_unit`, `shape_joint`, `form_core`, `treat_core`, `activate_joint`) are confirmed completed  
- No intermediate steps (e.g., calibration, packaging) are required  

## Inputs / Expected Context
- Completed outputs: `assemble_unit`, `shape_joint`, `form_core`, `treat_core`, `activate_joint`  
- Available work units (minimum 1 required for `tune_unit` execution)  

## Workflow
1. Verify all prerequisite outputs are present in `available_outputs`  
2. [reuse skill: direct-tool-application | when: tune_unit required | provides: tune_unit output]  
3. Confirm `output:tune_unit` is generated via inspection  
4. Submit completed workpiece using `finish_work_order` or `deliver`  

## Verification
- Confirm `output:tune_unit` appears in `available_outputs`  
- Validate submission success via inspection or delivery acceptance  
- Ensure no unnecessary processing steps were executed  

## Constraints / Guardrails
- Only applicable when all prerequisite outputs are confirmed completed  
- Cannot handle workflows requiring intermediate steps (e.g., calibration, packaging)  
- Does not account for hidden dependencies not detected in starting_stock  

## Output
- `output:tune_unit` from successful `tune_unit` execution  
- Submission confirmation via `finish_work_order` or `deliver`
