---
name: dependency-w06-r18
description: |
  Provisional Skill for Packaging-Station Output with Form-Core Reuse
---

### Provisional Skill for Packaging-Station Output

**Supported Rules & Observations**  
The trajectory establishes that **`package_unit`** requires **`assemble_unit`** as a prerequisite (observed in step 5, where `assemble_unit` was completed before the failed `package_unit` attempt). However, the failure at step 6 indicates **missing_processing_prerequisite**, ruling out that `assemble_unit` alone suffices for `package_unit`.  

**Untested Possibilities**  
- **Required Input Missing**: The trajectory does not confirm whether `package_unit` also requires `tune_unit` (untested, as `tune_unit` was never executed).  
- **Order Dependency**: The failure could imply a dependency on `calibrate_bench` or `treat_core` in a specific sequence (unconfirmed, as these were completed earlier but not validated as prerequisites).  

**Unresolved Cases**  
- The exact acceptance rule for `package_unit` remains unspecified. The failure does not clarify whether `tune_unit`, `activate_joint`, or another step was required.  
- Alternative explanations (e.g., `package_unit` requiring `assemble_unit` + `treat_core`) are preserved due to insufficient evidence.  

**Actionable Insight**  
To produce `output:package_unit`, **`assemble_unit` is necessary but not sufficient**. Further testing is required to identify additional prerequisites (e.g., `tune_unit`) or sequence dependencies.

## Inputs / Expected Context
- Starting stock with `output:assemble_unit` and `output:form_core` (via [reuse skill: form-core-output | when: core formation needed | provides: formed core])
- Sufficient work units (1 unit consumed for `package_unit`)

## Workflow
1. Confirm `output:assemble_unit` is available from prior processing.
2. Confirm `output:form_core` is available via [reuse skill: form-core-output | when: core formation needed | provides: formed core].
3. Execute the `package_unit` tool at the packaging station.
4. Confirm the production of `output:package_unit` via inspection.

## Verification
Check `available_outputs` after processing to confirm `output:package_unit` is present.
