---
name: dependency-w08-r17
description: |
  Provisional Skill: Packaging-Station Output Dependency with Reuse
---

### Provisional Skill: Packaging-Station Output Dependency with Reuse

**Established Rule:**  
To produce the `output:package_unit`, the `tune_unit` operation must be completed prior to packaging. This is inferred from the failure at step 5, where the `package_unit` attempt resulted in `missing_processing_prerequisite` despite completing `assemble_unit`, `shape_joint`, and `calibrate_bench`. The trajectory shows no execution of `tune_unit`, which may be a required input for packaging.

**Observations:**  
- The workpiece had `output:form_core` and `output:treat_core` preloaded but no `output:tune_unit`.  
- The `package_unit` tool was invoked without prior `tune_unit` completion, leading to irreversible failure.  
- The `tune_unit` operation was available in the toolset but never executed in this episode.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `calibrate_bench` or `assemble_unit` alone are insufficient for packaging (as their completion did not prevent the later failure).  
- **Untested:** Whether `tune_unit` is the *only* prerequisite for `package_unit`, or if other steps (e.g., `activate_joint`) might also be required.  

**Alternative Explanations Preserved:**  
The dependency graph for `package_unit` is not fully observed. While `tune_unit` is a likely missing prerequisite, the system’s fixed acceptance rules could require additional steps not tested here. Future tasks should verify if `tune_unit` is part of the packaging-station’s input requirements.  

**Applicability:**  
This rule applies to work orders targeting `output:package_unit` when `tune_unit` is not already present in the starting stock.

## Inputs / Expected Context
- [reuse skill: calibrate-bench | when: prerequisite for tune_unit | provides: calibrated fixture output]  
- Workpiece must have sufficient work units to complete `tune_unit` and `package_unit`.  

## Workflow
1. Confirm `output:calibrate_bench` is available (via inspection or prior execution).  
2. Execute `tune_unit` to generate `output:tune_unit`.  
3. Verify `output:tune_unit` is available before invoking `package_unit`.  
4. Run the `package_unit` tool to produce the final output.  

## Verification
- The `inspect` tool confirms `output:tune_unit` is available in `available_outputs` before `package_unit` execution.  
- No errors or missing prerequisites are reported during `tune_unit` or `package_unit`.  

## Constraints / Guardrails
- Repeating `tune_unit` after completion will scrap the workpiece.  
- `calibrate_bench` must be completed before `tune_unit` to avoid dependency failures.  
- `package_unit` must not be invoked without `tune_unit` completion.
