---
name: dependency-w06-r17
description: |
  Provisional Skill: **Tuning-Station Output Dependency with Form-Core Reuse**
---

### Provisional Skill: **Tuning-Station Output Dependency with Form-Core Reuse**

**Observed Conditions:**  
The trajectory shows that executing [reuse skill: form-core-output | when: need to produce output:form_core | provides: output:form_core], `activate_joint`, `shape_joint`, and `assemble_unit` (steps 1–4) did not satisfy the prerequisite for `tune_unit` (step 5). The failure (`candidate_void`) indicates that the `tune_unit` operation required an unmet dependency, despite the availability of `output:assemble_unit` and other intermediate outputs.  

**Supported Rules:**  
- To produce `output:tune_unit`, steps beyond `assemble_unit` are required.  
- The failure rules out the possibility that `assemble_unit` alone suffices for `tune_unit`.  

**Untested Possibilities:**  
- A missing prerequisite could involve an unexecuted step (e.g., `package_unit`, `calibrate_bench`, or `treat_core` refinement).  
- Alternative sequences (e.g., reordering operations or adding intermediate processing) might resolve the dependency.  

**Unresolved Cases:**  
- The exact prerequisite for `tune_unit` is not specified in the tools or trajectory.  
- The starting_stock included `output:treat_core`, but its role in the dependency chain remains unverified.  

**Preserved Explanations:**  
The failure does not confirm whether `tune_unit` requires additional processing, resource allocation, or a different order of operations. Further testing is needed to isolate the missing condition.

## Workflow
1. [reuse skill: form-core-output | when: need to produce output:form_core | provides: output:form_core]
2. Execute `activate_joint` at the joint-activation station.
3. Execute `shape_joint` at the joint-shaping station.
4. Execute `assemble_unit` at the assembly station.
5. Attempt `tune_unit` at the tuning station, verifying if prerequisites are met.

## Verification
Check `available_outputs` after each step to confirm intermediate outputs (`output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`) are present before proceeding. Confirm `output:tune_unit` production or identify missing dependencies.
