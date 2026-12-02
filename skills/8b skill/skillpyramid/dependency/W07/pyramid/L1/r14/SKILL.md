---
name: dependency-w07-r14
description: |
  Provisional Skill: Assembly-Station Prerequisites with direct-tool-execution reuse
---

### Provisional Skill: Assembly-Station Prerequisites  
**Purpose**  
Ensure `assemble_unit` prerequisites (`calibrate_bench`, `form_core`) are met before attempting execution using direct tool execution.  

**When to Use**  
For work orders targeting `output:assemble_unit` with starting_stock containing `treat_core` and `activate_joint` but lacking `calibrate_bench`.  

**Inputs / Expected Context**  
- Starting_stock includes `treat_core` and `activate_joint`  
- `calibrate_bench` and `form_core` must be available in `available_outputs`  
- No missing prerequisites for `assemble_unit`  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: calibrate_bench and form_core are available | provides: direct tool initiation]  
2. Validate `assemble_unit` can proceed with confirmed prerequisites  

**Verification**  
Confirm `calibrate_bench` and `form_core` appear in `available_outputs` before attempting `assemble_unit`.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece  
- Requires explicit confirmation of prerequisites via `inspect`  

**Output**  
`output:assemble_unit` becomes available for execution
