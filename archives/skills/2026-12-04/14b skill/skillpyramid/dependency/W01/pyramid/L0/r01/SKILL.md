---
name: dependency-w01-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Established Rules:**  
- The `treat_core` operation directly produces the required `output:treat_core` when executed on the initial stock.  
- Inspection confirms availability of `output:treat_core` after successful treatment.  
- Submission via `finish_work_order` completes the work order once the target output is present.  

**Untested Possibilities:**  
- Whether alternative paths (e.g., forming then treating the core) could also achieve the target.  

**Evidence-Ruled-Out Cases:**  
- No need for intermediate steps like `form_core` or `assemble_unit` in this specific case, as the target output is produced directly by `treat_core`.  

**Unresolved Cases:**  
- Whether resource constraints or other dependencies might necessitate alternative workflows in different contexts.  

**Applicability:**  
This skill applies when the target is solely `output:treat_core` and no additional product rules require supplementary operations.
