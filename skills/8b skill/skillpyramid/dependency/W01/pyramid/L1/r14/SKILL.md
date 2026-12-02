---
name: dependency-w01-r14
description: |
  Provisional Skill: **Assembly Requires Shaped Joint**
---

### Provisional Skill: **Assembly Requires Shaped Joint**

**Purpose**  
Ensure the `shape_joint` tool is executed before `assemble_unit` to satisfy the prerequisite for producing `output:assemble_unit`.

**When to Use**  
- Target deliverable requires `output:assemble_unit`  
- No prior completion of `shape_joint` is detected in `episode_completed_operations`  
- Starting stock contains `treat_core` but not `shape_joint`  

**Inputs / Expected Context**  
- Availability of `treat_core` in starting stock  
- Absence of `shape_joint` in completed operations  
- Explicit target output `output:assemble_unit`  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: shape_joint required | provides: shaped joint]  
2. Inspect to confirm `output:shape_joint` is available  
3. Execute `assemble_unit` to produce `output:assemble_unit`  
4. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:shape_joint` appears in `available_outputs`  
- Ensure `output:assemble_unit` is produced after `shape_joint`  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable when `shape_joint` is a prerequisite for `assemble_unit`  
- Fails if `shape_joint` is already completed or missing from starting stock  
- Does not handle sequential workflows beyond this dependency  

**Output**  
- `output:assemble_unit` produced by `assemble_unit` after `shape_joint` is completed
