---
name: dependency-w07-r02
description: |
  Provisional Skill: Form Core Directly from Treated Stock
---

### Provisional Skill: Form Core Directly from Treated Stock  
**Supported Rules**:  
- If the target is `output:form_core` and `output:treat_core` is already in starting_stock, use `form_core` directly without intermediate steps.  
- Confirm availability via `inspect` before processing to avoid redundant actions.  
- Submit via `finish_work_order` for local orders requiring only the target output.  

**Observations**:  
- The trajectory confirms `output:treat_core` was present in starting_stock, enabling `form_core` to produce `output:form_core` without prior calibration or assembly steps.  
- Inspection after `form_core` validated the output, ensuring no missing prerequisites.  
- Submission via `finish_work_order` succeeded, aligning with the target's acceptance rule.  

**Unresolved Cases**:  
- If the target required additional outputs (e.g., `assemble_unit` or `package_unit`), this skill would not apply.  
- If `output:treat_core` were absent, the skill would fail, necessitating alternative steps (e.g., `treat_core`).  

**Caveats**:  
- This skill assumes the target is a single output (`output:form_core`) and does not generalize to product orders requiring multiple outputs.  
- The sequence of `inspect → form_core → inspect → submit` is optimal here but may vary with different acceptance rules.
