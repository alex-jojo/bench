---
name: dependency-w08-r15
description: |
  Provisional Skill: Calibrate Bench Prerequisite
---

### Provisional Skill: Calibrate Bench Prerequisite

**Established Rule:**  
To produce the `output:calibrate_bench` (calibrated fixture), the `assemble_unit` operation must be completed before attempting `calibrate_bench`. This is inferred from the failure at step 5, where `calibrate_bench` triggered a `missing_processing_prerequisite` error despite prior steps generating unrelated outputs (`output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:form_core`). The absence of `output:assemble_unit` in available outputs at step 5 confirms this dependency.

**Untested Possibility:**  
Other prerequisites (e.g., `output:package_unit`, `output:tune_unit`) might also be required for `calibrate_bench`, but the evidence rules out the possibility of completing `calibrate_bench` without `assemble_unit`. The trajectory does not confirm whether `assemble_unit` is a universal prerequisite for all calibration tasks or if it is specific to this work order.

**Alternative Explanations Preserved:**  
- The `calibrate_bench` tool might require a different untested input (e.g., a base worksheet or unmentioned resource).  
- The `starting_stock` might implicitly include `assemble_unit` as a pre-existing state, though this contradicts the explicit "No listed processing operation has been performed" note.  

**Actionable Insight:**  
For future tasks targeting `output:calibrate_bench`, prioritize `assemble_unit` before calibration. Avoid assuming direct dependencies on unrelated outputs like `form_core` or `treat_core`.
