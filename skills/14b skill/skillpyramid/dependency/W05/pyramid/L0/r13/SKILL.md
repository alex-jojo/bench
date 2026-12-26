---
name: dependency-w05-r13
description: |
  Provisional Skill: Assemble-Unit Prerequisites
---

### Provisional Skill: Assemble-Unit Prerequisites

**Observed Conditions:**
- The `assemble_unit` tool failed due to a "missing_processing_prerequisite" when executed after `treat_core` but without prior `form_core`.
- `treat_core` was successfully completed, but the `assemble_unit` step could not proceed, indicating that `form_core` is a required prerequisite for `assemble_unit` (or for `treat_core` to be validly used in this context).

**Established Rules:**
- To execute `assemble_unit`, the `form_core` step must be completed first, as it is a prerequisite for `treat_core` (or `treat_core` itself depends on `form_core`).
- `treat_core` alone is insufficient to satisfy `assemble_unit`'s input requirements.

**Untested Possibilities:**
- Whether `form_core` is a direct prerequisite for `assemble_unit` (bypassing `treat_core`) remains untested in this case.
- Whether `assemble_unit` could succeed if `form_core` and `treat_core` were both completed in sequence.

**Alternative Explanations:**
- The failure might also stem from missing dependencies unrelated to `form_core`, such as unlisted inputs for `assemble_unit` (e.g., `package_unit` or `calibrate_bench`), though the evidence does not support this.  
- The `treat_core` step may have been invalid due to missing inputs (e.g., `form_core`), which would explain why `assemble_unit` could not proceed.  

**Actionable Insight:**  
Always complete `form_core` before `treat_core` and `assemble_unit` to satisfy the inferred dependency chain. This case does not rule out other potential prerequisites but confirms the necessity of `form_core` in this workflow.
