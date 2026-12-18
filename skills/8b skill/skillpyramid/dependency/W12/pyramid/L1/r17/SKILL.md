---
name: dependency-w12-r17
description: |
  Provisional Skill: Packaging-Station Output Production with Reuse
---

### Provisional Skill: Packaging-Station Output Production with Reuse  
**Supported Rules**:  
- The `package_unit` tool requires all outputs in its acceptance rule to be completed before execution.  
- The `finish_work_order` tool must be used for submission if the target is a local or product order.  
- The `package_unit` step failed due to a **missing_processing_prerequisite**, indicating incomplete dependencies.  

**Observations**:  
- The trajectory completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit` (4 steps), but `package_unit` failed on step 5.  
- Starting stock included `form_core` and `treat_core`, but these were not explicitly required for `package_unit`.  
- The terminal cause explicitly rules out `package_unit` execution without additional prerequisites (e.g., `tune_unit` or unobserved steps).  

**Unresolved Cases**:  
- The exact acceptance rule for `package_unit` (e.g., required outputs) is unspecified.  
- The failure could stem from an untested dependency (e.g., `tune_unit` or calibration steps) or an incomplete sequence.  

**Applicability**:  
This skill applies to work orders targeting `output:package_unit` but requires verification of all prerequisites before attempting the tool. The failure in this case highlights the necessity of inspecting `available_outputs` via the `inspect` tool to confirm completeness.

## Purpose
Produce packaging-station output by reusing the direct-tool-application skill when prerequisites are met.

## When to Use
- Target deliverable requires `package_unit` output  
- Required inputs for `package_unit` are confirmed via `inspect`  
- No conflicting processing rules or prerequisites are observed  

## Inputs / Expected Context
- Completed outputs: `assemble_unit`, `calibrate_bench`, `activate_joint`, `shape_joint`  
- Available inputs: `form_core`/`treat_core` (if required)  
- No prior processing operations listed in starting_stock  

## Workflow
1. Verify completion of `assemble_unit` and `calibrate_bench`  
2. Inspect `available_outputs` to confirm `package_unit` prerequisites  
3. [reuse skill: direct-tool-application | when: inputs confirmed | provides: direct tool execution]  
4. Submit completed `package_unit` output via `finish_work_order`  

## Verification
- Confirm `package_unit` output in `available_outputs`  
- Validate submission success via inspection or delivery acceptance  
- Ensure no unnecessary processing steps were executed  

## Constraints / Guardrails
- Only applicable when prerequisites are confirmed via `inspect`  
- Relies on `direct-tool-application` for tool execution  
- Does not account for hidden dependencies not detected in starting_stock  

## Output
- `output:package_unit`  
- Submission confirmation via `finish_work_order`
