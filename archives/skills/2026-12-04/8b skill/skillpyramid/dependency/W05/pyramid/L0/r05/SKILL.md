---
name: dependency-w05-r05
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production  
**Supported Rules:**  
To produce the `output:assemble_unit` (assembly-station output), the following steps must be executed in sequence:  
1. **treat_core** → produces `output:treat_core`.  
2. **form_core** → produces `output:form_core`.  
3. **shape_joint** → produces `output:shape_joint`.  
4. **assemble_unit** → produces `output:assemble_unit`.  

**Applicability:**  
This sequence is required when the starting stock includes the `output:activate_joint` (already present) but lacks the intermediate outputs (`treat_core`, `form_core`, `shape_joint`). The final `assemble_unit` step depends on the prior three outputs.  

**Unresolved Cases:**  
- **Alternative Input Dependency:** The `shape_joint` step may implicitly rely on `output:activate_joint` (already present), but this is not explicitly stated in the rules.  
- **Order Flexibility:** The trajectory enforces `treat_core → form_core → shape_joint`, but no evidence rules out alternative sequences (e.g., `form_core → treat_core`).  

**Observations:**  
- The trajectory successfully completes the task in 5 steps, confirming the necessity of all four steps.  
- The `finish_work_order` tool is validly used after `assemble_unit`, as the target output is met.  
- No evidence supports skipping any step in the sequence.  

**Caveats:**  
A single successful episode does not confirm this sequence is universally required. Other configurations might vary based on starting stock or acceptance rules.
