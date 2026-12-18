---
name: dependency-w12-r11
description: |
  Form the core after ensuring treated core and shaped joint are completed via direct tool application
---

### Forming the Core Requires Treated Core and Shaped Joint  
**Supported Rules**:  
- `form_core` requires `treat_core` and `shape_joint` as prerequisites.  
- `shape_joint` must be executed before `form_core` (observed in the trajectory).  
- `calibrate_bench` and `tune_unit` are independent operations not directly required for `form_core` (evidence rules out their necessity for this task).  

**Observations**:  
- The trajectory failed at `form_core` due to a **missing_processing_prerequisite** (terminal cause).  
- `treat_core` was not executed, while `shape_joint` was completed.  
- `calibrate_bench` and `tune_unit` were performed but are not explicitly linked to `form_core` in the rules.  

**Unresolved Cases**:  
- Whether `calibrate_bench` or `tune_unit` are indirectly required for `form_core` (alternative explanation).  
- If `treat_core` is always mandatory for `form_core` (this case confirms it, but generalization requires further evidence).  

**Applicability**:  
- Use `treat_core` and `shape_joint` before `form_core` for this task.  
- Avoid unnecessary steps like `calibrate_bench` or `tune_unit` unless explicitly required by other rules.  

**Citation**:  
- The failure in the trajectory (`form_core` voided due to missing prerequisites) directly links the absence of `treat_core` to the error.  
- `shape_joint` was completed but did not suffice for `form_core`, confirming the need for `treat_core`.

## Purpose
Invoke `form_core` after verifying `treat_core` and `shape_joint` are completed via direct tool application.

## When to Use
- Target deliverable requires `form_core` with prerequisites `treat_core` and `shape_joint`
- Starting stock includes required inputs for direct tool application
- No conflicting processing rules or prerequisites are observed

## Inputs / Expected Context
- Available outputs from `treat_core` and `shape_joint` via direct tool application
- No prior processing operations listed in starting_stock for these prerequisites

## Workflow
1. [reuse skill: direct-tool-application | when: shape_joint is needed | provides: shape_joint]
2. [reuse skill: direct-tool-application | when: treat_core is needed | provides: treat_core]
3. Execute `form_core` when both prerequisites are confirmed in available_outputs
4. Submit the completed output via `finish_work_order` or `deliver` as appropriate

## Verification
- Confirm `shape_joint` and `treat_core` outputs are present in available_outputs
- Validate submission success via inspection or delivery acceptance
- Ensure no unnecessary processing steps were executed

## Constraints / Guardrails
- Only applicable when prerequisites are confirmed via direct tool application
- Cannot handle workflows requiring intermediate steps (e.g., calibration, core-forming)
- Does not account for hidden dependencies not detected in starting_stock

## Output
- `output:form_core` from successful execution
- Submission confirmation via `finish_work_order` or `deliver`
