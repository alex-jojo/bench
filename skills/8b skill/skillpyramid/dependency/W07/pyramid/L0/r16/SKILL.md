---
name: dependency-w07-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency
---

### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rule**: To produce `output:tune_unit`, the `assemble_unit` operation must be completed **before** `tune_unit`.  
**Applicability**: This rule applies when the target is `output:tune_unit` and the starting stock includes `output:treat_core` (as in this instance).  
**Observed Evidence**:  
- Step 4 failed with `missing_processing_prerequisite` when attempting `tune_unit` without prior `assemble_unit`.  
- Available outputs after step 3 included `output:form_core`, `output:shape_joint`, `output:activate_joint`, and `output:treat_core` (but not `assemble_unit`).  
**Unresolved Cases**:  
- The failure could also stem from unobserved prerequisites (e.g., `calibrate_bench` or `package_unit`), but the evidence rules out these as the direct cause.  
- `assemble_unit` remains the most plausible missing prerequisite, as it is a logical predecessor to `tune_unit` in assembly workflows.  
**Alternative Explanations**:  
- If `assemble_unit` were already completed (but not reported), the failure might reflect a different missing step.  
- The `tune_unit` tool might require additional inputs not tracked in this trajectory (e.g., `calibrate_bench` output).  

This skill emphasizes the necessity of `assemble_unit` for `tune_unit` but does not establish an absolute rule, as context-dependent prerequisites may vary.
