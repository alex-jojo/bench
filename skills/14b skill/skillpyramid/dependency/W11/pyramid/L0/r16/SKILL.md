---
name: dependency-w11-r16
description: |
  Provisional Skill: Packaging-Station Output Dependency
---

### Provisional Skill: Packaging-Station Output Dependency

**Observed Rule:**  
To produce the `output:package_unit`, the `output:assemble_unit` must be completed first. This is inferred from the failure of the `package_unit` step in the trajectory, which occurred despite having `output:form_core` and other intermediate outputs. The missing prerequisite was likely the assembly-station output, as the work order’s acceptance rules for a product require all outputs in its acceptance rule, and `assemble_unit` was not executed.

**Applicability:**  
This rule applies when the target is `output:package_unit` and the starting stock does not include `output:assemble_unit`. The trajectory confirms that omitting `assemble_unit` leads to a `missing_processing_prerequisite` error during packaging.

**Unresolved Cases:**  
- It is untested whether other outputs (e.g., `output:tune_unit` or `output:calibrate_bench`) are required for `package_unit` in addition to `assemble_unit`.  
- The exact acceptance rule for `output:package_unit` is not explicitly stated in the tool definitions, leaving room for alternative dependencies.  

**Evidence Summary:**  
- **Confirmed:** `package_unit` failed when `assemble_unit` was not completed.  
- **Ruled Out:** `package_unit` can be completed without `assemble_unit` (as this case shows).  
- **Untested:** Whether other dependencies (e.g., `output:treat_core` or `output:shape_joint`) are also required for `package_unit`.  

**Actionable Insight:**  
Future tasks targeting `output:package_unit` must prioritize completing `assemble_unit` before attempting packaging. Reuse of existing outputs (e.g., `output:treat_core`) should not substitute for required dependencies like `assemble_unit`.
