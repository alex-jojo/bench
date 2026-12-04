---
name: dependency-w05-r12
description: |
  Provisional Skill: **Activate Joint Before Shaping** (with prerequisite validation)
---

### Provisional Skill: **Activate Joint Before Shaping**

**Observations Establish:**  
- The `shape_joint` operation failed with a "missing_processing_prerequisite" error after `calibrate_bench` and `form_core` were completed.  
- The `treat_core` output was already present in the starting stock, but `activate_joint` was never executed.  
- The workpiece was scrapped due to incomplete prerequisites for `shape_joint`.  

**Supported Rules:**  
- `shape_joint` requires inputs that were not met in this trajectory. The failure implies that `activate_joint` (or another untested prerequisite) must be completed before `shape_joint` can succeed.  
- `calibrate_bench` and `form_core` alone are insufficient for `shape_joint`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `shape_joint` can be executed without `activate_joint` (evidence: failure after skipping it).  
- **Untested:** Whether other prerequisites (e.g., `assemble_unit`, `tune_unit`) or combinations of steps are required for `shape_joint`.  

**Alternative Explanations Preserved:**  
- The exact dependency graph for `shape_joint` is unresolved. While `activate_joint` is a likely prerequisite, the system does not explicitly define it. Future trials should test `activate_joint` before `shape_joint` to confirm.  

**Actionable Insight:**  
To produce `output:shape_joint`, delegate prerequisite validation to [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]. This ensures all required inputs (including `activate_joint`) are confirmed before proceeding.

--- SKILL 2 ---
name: core-formation-prerequisite-validation
description: Validate prerequisites for core operations before execution

# Core Formation Prerequisite Validation

## Purpose  
Ensure all required inputs for a core operation are available and valid before proceeding to prevent irreversible failures.

## When to Use  
Before executing any core operation (e.g., `treat_core`, `form_core`, `shape_joint`, `assemble_unit`) that requires prerequisite validation.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation (e.g., `treat_core`, `form_core`)  
- Acceptance rules for the target operation  

## Workflow  
[reuse skill: core-formation-prerequisite-validation | when: prerequisite validation needed | provides: confirmed input availability]
1. **Inspect** the workpiece to confirm availability of all required inputs for the target operation.  
2. **Check** that all required outputs from the starting stock or previously completed operations are explicitly listed in `available_outputs`.  
3. **Validate** that no missing prerequisites exist (e.g., unprocessed dependencies, unmet acceptance rules).  

## Verification  
- Confirm that all required inputs for the target operation are explicitly listed in `available_outputs` via `inspect`.  
- Ensure no `missing_processing_prerequisite` errors are reported during validation.  
- Verify that the validation step completes without errors before proceeding to the target operation.  

## Constraints / Guardrails  
- Must be executed before any core operation that relies on unverified prerequisites.  
- Cannot be bypassed; skipping validation guarantees failure for dependent operations.  

## Output  
- Confirmed availability of all required inputs for the target operation, ensuring safe execution.
