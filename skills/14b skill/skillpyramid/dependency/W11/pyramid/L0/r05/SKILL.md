---
name: dependency-w11-r05
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**  
- To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is evidenced by the trajectory where `form_core` was executed before `assemble_unit`, and `output:form_core` was available when `assemble_unit` was processed.  
- The `treat_core` output was already present in the starting stock, eliminating the need to process it explicitly.  

**Applicability:**  
- This rule applies when the target is `output:assemble_unit` and `treat_core` is pre-existing. The `form_core` step is mandatory to generate the required intermediate output for assembly.  

**Unresolved Cases:**  
- **Untested Possibilities:** Whether `calibrate_bench`, `shape_joint`, or other tools are prerequisites for `assemble_unit` in different configurations (not required here).  
- **Ruled Out:** `assemble_unit` cannot be completed without `form_core` in this instance, as attempting it without `form_core` would fail (per the irreversible failure rule).  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm if `form_core` is universally required for `assemble_unit` across all scenarios (e.g., if `treat_core` were missing). This example only establishes a dependency under the given starting conditions.
