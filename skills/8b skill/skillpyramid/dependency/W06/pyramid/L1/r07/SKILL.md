---
name: dependency-w06-r07
description: |
  Provisional Skill: Tuning-Station Output Production with Reuse of Shape-Joint
---

### Provisional Skill: Tuning-Station Output Production with Reuse of Shape-Joint  
**Supported Rules:**  
- To produce `output:tune_unit`, the following steps must be completed in sequence:  
  1. [reuse skill: reuse-shape-joint | when: output:activate_joint | provides: output:shape_joint]  
  2. **`assemble_unit`** (requires `output:form_core` and `output:shape_joint` from prior steps).  
  3. **`calibrate_bench`** (independent prerequisite, not derived from starting stock).  
  4. **`tune_unit`** (requires outputs from steps 1–3 and `output:treat_core` from starting stock).  
- **Submission** via `finish_work_order` is valid only after all four outputs (`output:tune_unit`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`) are available.  

**Observations:**  
- The trajectory confirms that `output:tune_unit` was achieved by completing these steps, with no irreversible failures.  
- The starting stock provided `output:activate_joint`, `output:form_core`, and `output:treat_core`, which were critical for downstream processing.  
- `output:calibrate_bench` was added via the `calibrate_bench` step, indicating it is not part of the starting stock.  

**Unresolved Cases:**  
- The dependency on `output:calibrate_bench` for `tune_unit` is inferred from this instance but not explicitly stated in the tools. Alternative explanations (e.g., `calibrate_bench` being optional) are ruled out by the successful completion of the trajectory.  
- The role of `output:treat_core` (from starting stock) in the tuning process remains unspecified, though its presence was necessary for the workflow.  

**Applicability:**  
This skill applies to work orders targeting `output:tune_unit` where the starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`. Independent operations like `calibrate_bench` may be required, but their necessity depends on the acceptance rules of the deliverable.
