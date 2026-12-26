---
name: dependency-w12-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rules:**  
- The `treat_core` operation alone produces the required `output:treat_core` when no prior processing exists (as indicated by starting_stock with no listed operations).  
- Inspection confirms availability of `output:treat_core` after successful treatment.  
- Submission via `finish_work_order` completes the work order once the target output is present.  

**Applicability:**  
This sequence applies when the target is `output:treat_core` and no prerequisites (e.g., `form_core`, `assemble_unit`) are required by the acceptance rules. The trajectory shows that `treat_core` can be executed directly on raw stock.  

**Unresolved Cases:**  
- No evidence confirms whether intermediate steps (e.g., `form_core` or `calibrate_bench`) are ever required for `output:treat_core` in other scenarios.  
- The acceptance rules for `output:treat_core` are not explicitly stated, so dependencies beyond this instance remain untested.  

**Observations from Trajectory:**  
1. Initial inspection confirmed no prior outputs.  
2. `treat_core` succeeded, generating the target output.  
3. Inspection validated the output’s availability.  
4. Submission completed the order without additional steps.  

**Untested Possibilities:**  
- Could `form_core` or `calibrate_bench` be prerequisites in other configurations?  
- Might `treat_core` fail if executed after other operations (e.g., `assemble_unit`)?  

This skill assumes direct treatment suffices here but preserves alternatives for other contexts.
