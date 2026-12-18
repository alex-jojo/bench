---
name: dependency-w07-r05
description: |
  Provisional Skill: Direct Assembly Completion
---

### Provisional Skill: Direct Assembly Completion  
**Supported Rule**: To fulfill a target requiring `output:assemble_unit`, execute the `assemble_unit` tool directly without prerequisites.  
**Applicability**: Valid when the starting stock includes unprocessed materials compatible with assembly, and no intermediate steps (e.g., core treatment, joint activation) are required by the acceptance rule.  
**Observed Validity**: The trajectory achieved success by performing `assemble_unit` as the fifth step, followed by `finish_work_order`. This confirms that the assembly-station output can be produced independently of other tools in this instance.  

**Untested Possibility**:  
- **Core preprocessing (e.g., `treat_core`, `form_core`)** might be optional in other workflows but were unnecessary here.  
- **Joint operations (`activate_joint`, `shape_joint`)** were not required for the assembly target in this case.  

**Evidence Rules Out**:  
- Requiring `treat_core` or `form_core` as prerequisites for `assemble_unit` in this instance (the trajectory succeeded without them).  
- The `finish_work_order` tool is valid for submission when the target output (`assemble_unit`) is available.  

**Preserved Alternative**:  
- Other workflows may demand additional steps (e.g., calibration `calibrate_bench` or packaging `package_unit`), but this instance’s acceptance rule only necessitates `assemble_unit`.  
- The sequence of operations (e.g., `treat_core` → `form_core`) may align with different product rules not applicable here.
