---
name: dependency-w07-r12
description: |
  Provisional Skill: **Activating the Joint is Required Before Shaping It**
---

### Provisional Skill: **Activating the Joint is Required Before Shaping It**

**Observations and Established Rules:**
- The trajectory shows that attempting to run `shape_joint` without prior activation resulted in a **missing_processing_prerequisite** error, permanently scrapping the workpiece.
- The `shape_joint` tool requires the **activated joint output** (from `activate_joint`) as a prerequisite, which was never produced in this instance.
- The available outputs at the time of the failed `shape_joint` call included `output:form_core` and `output:treat_core`, but **not** `output:activate_joint`.

**Untested Possibility vs. Ruled-Out Cases:**
- **Ruled Out**: Shaping the joint (`shape_joint`) without first activating it (`activate_joint`) is invalid. The error explicitly confirms this dependency.
- **Untested**: Whether other operations (e.g., `tune_unit`, `assemble_unit`) could indirectly satisfy the `shape_joint` prerequisite. However, the error indicates the missing input was direct and unmet.

**Alternative Explanations Preserved:**
- The system does not confirm whether `activate_joint` is the *only* valid path to enabling `shape_joint`. Other untested dependencies (e.g., calibration, packaging) are not ruled out but were not required in this case.

**Applicability:**
- This rule applies to any work order targeting `output:shape_joint` or similar joint-related outputs. Always verify that `activate_joint` is completed before invoking `shape_joint`.
