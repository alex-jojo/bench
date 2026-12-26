---
name: dependency-w09-r13
description: |
  Provisional Skill: Assemble Unit Requires Formed Core with Treated Core
---

### Provisional Skill: Assemble Unit Requires Formed Core with Treated Core

**Supported Rules:**  
- **Rule 1:** `assemble_unit` requires `form_core` as a prerequisite.  
- **Rule 2:** Processing dependencies must be fulfilled in the correct order (e.g., `form_core` → `[reuse skill: treat-core-operation | when: treat_core | provides: treated core]` → `assemble_unit`).  

**Applicability:**  
This rule applies to work orders targeting `output:assemble_unit` where the acceptance rule explicitly requires all outputs in its rule (e.g., a product or delivery order). Independent operations like `calibrate_bench` or `shape_joint` can be reordered if they do not conflict with dependencies.  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites for `form_core` (if applicable).  
- No prior `output:treat_core` in starting stock unless explicitly allowed.  

**Workflow**  
1. **Execute `form_core` tool** to generate `output:form_core`.  
2. **Reuse `treat-core-operation`** to produce `output:treat_core` (as a prerequisite for `form_core`).  
3. **Execute `assemble_unit` tool** to generate `output:assemble_unit`.  
4. **Verify output availability** via inspection.  

**Verification**  
- Confirm `output:form_core` and `output:treat_core` are in `available_outputs` after execution.  
- Ensure the operation is recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating `form_core` or `treat_core` after success scraps the workpiece.  
- No implicit prerequisites: Assumes `treat_core` can be applied directly unless restricted by context.  

**Output**  
- `output:assemble_unit` produced by the assembly station.
