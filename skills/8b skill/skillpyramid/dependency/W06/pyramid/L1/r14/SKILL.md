---
name: dependency-w06-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency with Joint Shaping Reuse
---

### Provisional Skill: Assembly-Station Output Dependency with Joint Shaping Reuse  
**Supported Rule**: To produce `output:assemble_unit`, the **calibrated fixture** (`output:calibrate_bench`) must be completed before `form_core` or `assemble_unit`.  

### Inputs / Expected Context
- `output:activate_joint` must be present in starting_stock.
- `output:calibrate_bench` must be completed before `assemble_unit`.

### Workflow
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]
2. Execute the `form_core` tool to generate `output:form_core`.
3. Execute the `assemble_unit` tool to generate `output:assemble_unit`.

### Verification
Check that `output:shape_joint`, `output:form_core`, and `output:assemble_unit` are available in `available_outputs`.

### Constraints / Guardrails
- This operation is single-use; repeating it after success will scrap the workpiece.
- Requires `output:activate_joint` to be present in starting_stock.
- `output:calibrate_bench` must be completed before `assemble_unit` can proceed.

### Output
- `output:assemble_unit` produced by the assembly station.
