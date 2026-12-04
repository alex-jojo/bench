---
name: dependency-w06-r05
description: |
  Provisional Skill: Assembly-Station Output Production (Delegated)
---

### Provisional Skill: Assembly-Station Output Production (Delegated)

**Supported Rules:**
- To produce the `output:assemble_unit`, this skill delegates to the broader workflow defined in `dependency-w06-r09` (Product Assembly and Delivery Workflow). This workflow inherently includes the required sequence of `treat_core` → `form_core` → `shape_joint` → `assemble_unit` as foundational steps, while also incorporating additional prerequisites like `calibrate_bench`, `tune_unit`, and `package_unit` for completeness.

**Applicability:**
- This skill is used when the target output is `output:assemble_unit` and the broader product assembly workflow is not required. It leverages the existing `dependency-w06-r09` skill to fulfill the necessary processing steps, ensuring alignment with hierarchical dependencies.

**Inputs / Expected Context:**
- Starting stock must include `output:activate_joint` (as required by `dependency-w06-r09`).
- No additional inputs are needed beyond what is required by the delegated workflow.

**Workflow:**
- [reuse skill: dependency-w06-r09 | when: producing `output:assemble_unit` | provides: `output:assemble_unit` via assembly-station output production]

**Verification:**
- Confirm that `output:assemble_unit` is available in `available_outputs` after execution, which is guaranteed by the delegated workflow.

**Constraints / Guardrails:**
- This skill assumes that `dependency-w06-r09` is already configured to handle the required prerequisites and outputs. Do not use this skill independently if the broader workflow is not applicable.

**Output:**
- `output:assemble_unit` (produced via the delegated workflow in `dependency-w06-r09`)
