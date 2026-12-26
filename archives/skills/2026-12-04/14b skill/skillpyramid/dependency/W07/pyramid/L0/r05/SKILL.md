---
name: dependency-w07-r05
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production

**Supported Rules & Observations:**  
- To produce `output:assemble_unit`, the trajectory shows that **`treat_core` → `form_core` → `activate_joint` → `shape_joint`** must be completed sequentially before invoking `assemble_unit`. These steps were necessary in this instance, as their outputs (`output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`) were prerequisites for `assemble_unit` execution.  
- The work order succeeded only after all five required outputs (including `assemble_unit`) were completed, confirming that **all outputs in the acceptance rule for the target must be present** (per `finish_work_order` logic).  

**Applicability:**  
- This sequence applies to work orders targeting `output:assemble_unit` when starting from unprocessed stock. Reordering independent operations (e.g., `calibrate_bench`, `package_unit`) is permissible but not required here.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibility:** Could `form_core` or `treat_core` be omitted if the core is already pre-treated/formed? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case:** Repeating a completed operation (e.g., re-running `treat_core`) would scrap the workpiece, as observed in the "processing is single-use" rule.  

**Preserved Explanations:**  
- The trajectory does not confirm whether intermediate steps (e.g., `activate_joint` vs. `shape_joint` order) are strictly required or if alternative paths exist. This instance only validates one valid sequence.
