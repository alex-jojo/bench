---
name: dependency-w11-r13
description: |
  Provisional Skill: Assembly-Station Output Production
---

### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**
- To produce `output:assemble_unit`, prerequisites likely include completing `form_core` and `treat_core` (as inferred from the failure to assemble_unit despite completing treat_core but missing form_core in available outputs).
- `assemble_unit` requires all outputs in its acceptance rule, which may include `form_core`, `treat_core`, and other untested dependencies.

**Applicability:**
- This rule applies when the workpiece lacks `form_core` (not present in starting_stock or generated in the trajectory) and attempts to assemble_unit fail due to missing prerequisites.
- Independent operations like `calibrate_bench`, `tune_unit`, and `shape_joint` can be performed in parallel but do not fulfill assembly-unit prerequisites.

**Unresolved Cases:**
- The exact acceptance rule for `assemble_unit` is not explicitly observed. While `treat_core` was completed, the missing `form_core` (not generated in the trajectory) likely caused the failure. Alternative explanations (e.g., missing `package_unit` or `activate_joint`) are ruled out by the observed starting_stock and available_outputs.
- A single example cannot confirm whether `form_core` is universally required for `assemble_unit` or if other configurations might bypass it.
