---
name: dependency-w02-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency

**Supported Rules:**  
- The `assemble_unit` tool requires the **treated core** (already present in starting stock) and the **formed core** (produced by `form_core`).  
- Additional prerequisites may include the **calibrated fixture** (`calibrate_bench`) or **activated joint** (`activate_joint`), as these were completed in prior steps.  

**Applicability:**  
- The observed failure in `assemble_unit` (step 4) indicates a **missing prerequisite** despite completing `form_core`, `calibrate_bench`, and `activate_joint`.  
- The **treated core** (starting stock) and **formed core** (step 3) are sufficient for `assemble_unit` only if no further dependencies exist.  

**Unresolved Cases:**  
- The **exact missing prerequisite** for `assemble_unit` remains untested. Possible candidates include:  
  - The **treated core** needing further processing (e.g., `treat_core`), though it is already present.  
  - An unobserved dependency on the **calibrated fixture** or **activated joint** (steps 2 and 1).  
- The failure does not definitively rule out **treat_core** as a prerequisite, but the starting stock already includes the treated core, making its reprocessing unnecessary.  

**Alternative Explanations:**  
- The `assemble_unit` step may require **all prior steps** (`activate_joint`, `calibrate_bench`, `form_core`, and `treat_core`) to be completed, but this is not explicitly stated in the rules.  
- The **missing prerequisite** could be a hidden dependency not inferred from the starting stock or prior steps.  

**Caveat:**  
- A single failure does not confirm or deny a rule. Further testing is required to identify the exact dependency chain for `assemble_unit`.
