---
name: dependency-w02-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The assembly-station output (`output:assemble_unit`) requires the **shaped joint** (`output:shape_joint`) in addition to the **treated core** (`output:treat_core`) and **formed core** (`output:form_core`). The failure to complete `assemble_unit` in the trajectory indicates that the **shape_joint** was missing, even though the treated core and formed core were available.  

**Observed Conditions:**  
- The `assemble_unit` step failed due to a **missing prerequisite** (`shape_joint`), despite the presence of `treat_core` (starting stock) and `form_core` (processed).  
- The `shape_joint` was not executed in the trajectory, and its absence was the critical factor in the failure.  

**Tested Possibility:**  
The evidence rules out the possibility that `assemble_unit` can be completed without the `shape_joint`, as the step resulted in a **candidate void** (irreversible failure) when the required input was missing.  

**Untested Possibility:**  
The `assemble_unit` might still require additional inputs (e.g., `calibrate_bench` or `activate_joint`), but the trajectory’s failure is definitively tied to the missing `shape_joint`. Alternative explanations (e.g., resource constraints) are preserved, but the observed outcome directly links the failure to the unprocessed `shape_joint`.  

**Key Rule:**  
A local order (e.g., `assemble_unit`) requires **all named outputs** in its acceptance rule. The failure to produce `output:assemble_unit` confirms that the `shape_joint` is a necessary input, even if not explicitly stated in the starting stock.
