---
name: dependency-w05-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rules:**  
- The `assemble_unit` tool requires the `treat_core` output as a prerequisite (observed in the trajectory where `treat_core` was produced before the failed `assemble_unit` attempt).  
- The `assemble_unit` tool may also require additional outputs not yet identified (e.g., `form_core`, `calibrate_bench`, or others) to satisfy its acceptance rule.  

**Observations:**  
- The `assemble_unit` tool failed at step 4 despite the presence of `output:activate_joint`, `output:shape_joint`, and `output:treat_core` (produced in step 2).  
- The terminal cause was "missing_processing_prerequisite," indicating that `assemble_unit` requires at least one unmet input.  

**Unresolved Cases:**  
- The exact prerequisites for `assemble_unit` remain undetermined. While `treat_core` is confirmed as a partial requirement, other steps (e.g., `form_core`, `calibrate_bench`, or `tune_unit`) may also be necessary.  
- The starting stock included `output:shape_joint` and `output:activate_joint`, but their sufficiency for `assemble_unit` is untested.  

**Caveats:**  
- A single failure does not confirm or deny dependencies. Further experiments are needed to isolate required inputs.  
- The `assemble_unit` tool may have hidden constraints (e.g., resource limits, sequence dependencies) not captured in the trajectory.
