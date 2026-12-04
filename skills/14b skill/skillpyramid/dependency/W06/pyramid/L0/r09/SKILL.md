---
name: dependency-w06-r09
description: |
  Provisional Skill: **Product Assembly and Delivery Workflow**
---

### Provisional Skill: **Product Assembly and Delivery Workflow**

**Supported Rules and Observations**  
- **Required Inputs**: The starting stock includes `output:activate_joint` and `output:treat_core`, but not `output:form_core`, `output:shape_joint`, or other intermediate outputs.  
- **Processing Dependencies**: This skill delegates to the narrower workflow defined in `dependency-w06-r05` (Assembly-Station Output Production) to fulfill the required sequence of `treat_core` → `form_core` → `shape_joint` → `assemble_unit`. Additional prerequisites like `calibrate_bench`, `tune_unit`, and `package_unit` are handled directly within this broader workflow.

**Applicability**  
- This skill is used when the target output is `output:assemble_unit` and the broader product assembly workflow is required. It leverages the existing `dependency-w06-r05` skill to fulfill the foundational processing steps, ensuring alignment with hierarchical dependencies.

**Inputs / Expected Context**  
- Starting stock must include `output:activate_joint` (as required by `dependency-w06-r05`).  
- No additional inputs are needed beyond what is required by the delegated workflow.

**Workflow**  
- [reuse skill: dependency-w06-r05 | when: producing `output:assemble_unit` | provides: `output:assemble_unit` via assembly-station output production]  
- Execute `calibrate_bench` (produces `output:calibrate_bench`).  
- Execute `tune_unit` (produces `output:tune_unit`).  
- Execute `package_unit` (produces `output:package_unit`).  
- Submit via `deliver` tool.

**Verification**  
- Confirm that `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` are available in `available_outputs` after execution, which is guaranteed by the delegated workflow and direct processing steps.

**Constraints / Guardrails**  
- This skill assumes that `dependency-w06-r05` is already configured to handle the required prerequisites and outputs. Do not use this skill independently if the narrower workflow is not applicable.  
- Ensure `calibrate_bench`, `tune_unit`, and `package_unit` are executed in sequence after `assemble_unit` to meet delivery acceptance rules.

**Output**  
- `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit` (produced via the delegated workflow in `dependency-w06-r05` and direct processing steps)
