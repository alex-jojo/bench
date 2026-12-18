---
name: dependency-w12-r19
description: |
  Skill: Product Acceptance Workflow for `product-orion` with direct tool application reuse
---

### Skill: Product Acceptance Workflow for `product-orion`  
**Supported Rules**:  
- **Required Outputs**: `product-orion` necessitates all outputs in its acceptance rule, which includes the starting stock (`form_core`, `treat_core`) and additional processed outputs.  
- **Processing Order**: Independent operations can be reordered, but all prerequisites must be completed before submission.  
- **Submission Condition**: `finish_work_order` requires the workpiece to meet the target, which depends on completing all required outputs.  

**Observations**:  
- The trajectory completed **4/5 required outputs** (`activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`) but missed **one critical step** (likely `package_unit` or `tune_unit`).  
- The terminal rejection (`publication_rejected`) confirms the missing output invalidated the submission.  

**Unresolved Cases**:  
- **Untested Possibility**: The missing output could be `package_unit` or `tune_unit`, as neither was executed.  
- **Evidence Rules Out**: Reordering or omitting steps beyond the 4 completed ones (e.g., skipping `package_unit`) directly caused the failure.  

**Preserved Alternatives**:  
- The workflow must ensure all outputs in the acceptance rule are completed before submission.  
- The exact missing step remains undetermined without further data, but the error is tied to incomplete processing.  

**Applicability**: This skill applies to any instance where `product-orion` is the target, requiring all listed outputs to be fulfilled.

## Purpose
Invoke direct tool applications for required outputs while ensuring all acceptance rule outputs are completed before submission.

## When to Use
- Target deliverable requires tool-based outputs (e.g., `treat_core`, `activate_joint`, `shape_joint`)
- Starting stock includes necessary inputs for direct tool application
- Submission depends on completing all required outputs in the acceptance rule

## Inputs / Expected Context
- Required outputs from acceptance rule (`form_core`, `treat_core`, and others)
- Available starting stock or prior outputs for direct tool application
- No conflicting processing rules or prerequisites observed

## Workflow
1. [reuse skill: direct-tool-application | when: required input available | provides: direct tool output]
2. Verify all required outputs in the acceptance rule are completed
3. Execute `finish_work_order` to submit the workpiece for delivery acceptance
4. Confirm submission success via inspection or delivery acceptance

## Verification
- Confirm all required outputs are present in available_outputs
- Validate submission success via inspection or delivery acceptance
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when no prerequisites are observed in starting_stock
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- Completed outputs from direct tool applications
- Submission confirmation via `finish_work_order`
