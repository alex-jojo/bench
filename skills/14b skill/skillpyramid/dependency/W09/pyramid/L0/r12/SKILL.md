---
name: dependency-w09-r12
description: |
  Provisional Skill: Shaped Joint Production Prerequisites
---

### Provisional Skill: Shaped Joint Production Prerequisites

**Established Rules:**
- To produce the shaped joint output (`output:shape_joint`), the `shape_joint` tool requires specific prerequisites not met in the observed trajectory.
- The attempt to run `shape_joint` after `assemble_unit` failed due to a **missing processing prerequisite**, indicating incomplete or incorrect prior steps.

**Observations:**
- The trajectory included `form_core` (producing `output:form_core` and `output:treat_core`) and `assemble_unit` (producing `output:assemble_unit`), but `shape_joint` failed.
- Available outputs at the time of `shape_joint` execution were insufficient to satisfy its input requirements, as inferred from the `missing_processing_prerequisite` error.

**Untested Possibility vs. Ruled-Out Cases:**
- **Ruled Out:** The combination of `output:form_core`, `output:treat_core`, and `output:assemble_unit` alone suffices for `shape_joint` (evidence contradicts this).
- **Untested Possibility:** The `activate_joint` tool (`output:activate_joint`) may be a required prerequisite for `shape_joint`, as it was not executed in the trajectory.

**Alternative Explanations Preserved:**
- Other untested dependencies (e.g., `calibrate_bench`, `tune_unit`) might also be required for `shape_joint`, but no evidence supports or refutes this.

**Applicability:**
- This rule applies to work orders targeting `output:shape_joint`. Prioritize verifying prerequisites like `activate_joint` before attempting `shape_joint`.
