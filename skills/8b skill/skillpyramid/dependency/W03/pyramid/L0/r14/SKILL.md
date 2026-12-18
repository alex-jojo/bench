---
name: dependency-w03-r14
description: |
  Provisional Skill: Assemble Unit Requires Shaped Joint
---

### Provisional Skill: Assemble Unit Requires Shaped Joint

**Supported Rules:**  
- The `assemble_unit` operation requires the `output:shape_joint` as a prerequisite, inferred from the failure to complete the task when this output was absent.  
- The `shape_joint` tool must be executed before `assemble_unit` to satisfy the acceptance rule for the target deliverable.  

**Applicability:**  
- This rule applies to work orders targeting `output:assemble_unit` where the starting stock does not include `output:shape_joint`.  
- It is valid in contexts where the `assemble_unit` acceptance rule explicitly or implicitly depends on a shaped joint.  

**Unresolved Cases:**  
- Alternative explanations for the failure include missing dependencies like `output:treat_core` (already present) or `output:form_core` (produced but not required). However, the observed failure and the absence of `output:shape_joint` in the available outputs at step 5 strongly suggest this is the critical missing prerequisite.  

**Evidence Rules Out:**  
- The failure was not due to the absence of `output:treat_core` (initial stock included it) or `output:form_core` (produced in step 4).  
- The `assemble_unit` step could not proceed without `output:shape_joint`, which was not generated in the trajectory.  

**Preserved Alternatives:**  
- The `assemble_unit` might require additional outputs not observed in this case (e.g., `output:calibrate_bench` or `output:tune_unit`), but the terminal cause explicitly points to a missing prerequisite, making `output:shape_joint` the most plausible untested possibility.  

**Actionable Insight:**  
Future work orders targeting `assemble_unit` must ensure `shape_joint` is executed prior to assembly, even if not explicitly stated in tool descriptions. This avoids the "missing_processing_prerequisite" error observed here.
