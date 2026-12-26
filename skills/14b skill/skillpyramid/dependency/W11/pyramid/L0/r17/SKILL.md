---
name: dependency-w11-r17
description: |
  Provisional Skill: **Tune Unit Prerequisite for Packaging**
---

### Provisional Skill: **Tune Unit Prerequisite for Packaging**

**Observations:**  
The trajectory shows that attempting `package_unit` failed with a `missing_processing_prerequisite` error after completing `assemble_unit`, `shape_joint`, and other steps. The available outputs at the time included `output:assemble_unit` but not `output:tune_unit`. The work order's target required `output:package_unit`, which likely depends on `tune_unit` (as it was listed in the tools but not executed). The evidence rules out completing `package_unit` without first completing `tune_unit`.

**Untested Possibility:**  
Other prerequisites (e.g., `treat_core` or `form_core`) might also be required for `package_unit`, but these were already present in the starting stock and not explicitly linked to the failure.  

**Applicability:**  
This rule applies to product orders requiring `output:package_unit` when `tune_unit` is not explicitly included in the starting stock. Independent operations like `calibrate_bench` or `shape_joint` can be reordered but do not substitute for missing prerequisites.  

**Unresolved Cases:**  
The exact acceptance rules for `package_unit` are not fully specified, so alternative dependencies (e.g., `treat_core` or `assemble_unit` alone) remain plausible but untested.
