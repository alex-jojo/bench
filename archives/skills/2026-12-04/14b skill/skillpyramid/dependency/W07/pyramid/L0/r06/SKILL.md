---
name: dependency-w07-r06
description: |
  Provisional Skill: Calibrate Fixture Output Workflow
---

### Provisional Skill: Calibrate Fixture Output Workflow

**Established Rules from Observations:**
- To produce `output:calibrate_bench`, the sequence `shape_joint` → `assemble_unit` → `calibrate_bench` is required.  
- Pre-existing outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`) in starting_stock do not bypass the need for `shape_joint` and `assemble_unit` in this instance.  
- Submission via `finish_work_order` succeeds only after `output:calibrate_bench` is available.  

**Untested Possibilities:**  
- Could `assemble_unit` precede `shape_joint`? (Order of independent operations may be flexible, but this case does not test it.)  
- Might pre-existing outputs (e.g., `output:activate_joint`) substitute for `shape_joint`? (Not ruled out here, as their relationship is untested.)  

**Evidence-Ruled-Out Cases:**  
- Skipping `shape_joint` or `assemble_unit` before `calibrate_bench` would fail (as these steps were explicitly required in this successful case).  

**Alternative Explanations Preserved:**  
- The necessity of `shape_joint` and `assemble_unit` might depend on unstated prerequisites or contextual rules not observed here.  
- Other trajectories might allow shortcuts if different starting_stock or acceptance rules apply.  

This skill reflects the observed dependencies in this instance but avoids overgeneralization.
