---
name: dependency-w06-r14
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency

**Observed Rule:**  
The `assemble_unit` tool requires prerequisites not explicitly met in this case. The attempt to run `assemble_unit` after `form_core` and with `output:activate_joint` and `output:treat_core` available resulted in irreversible failure due to a "missing_processing_prerequisite." This establishes that `assemble_unit` cannot be executed without fulfilling unobserved dependencies.

**Applicability:**  
- **Confirmed Requirements:** The current trajectory shows that `assemble_unit` fails when the workpiece lacks certain prerequisites (not yet identified).  
- **Untested Possibilities:** The missing prerequisite could involve operations like `calibrate_bench`, `shape_joint`, or other intermediate steps not attempted here.  
- **Alternative Explanations:** The failure might stem from incomplete processing of the core (e.g., `treat_core` vs. `form_core`), uncalibrated fixtures, or unshaped joints.  

**Unresolved Cases:**  
This single example cannot confirm whether `calibrate_bench` or `shape_joint` are required for `assemble_unit`. Further testing is needed to distinguish between these possibilities.  

**Preserved Constraints:**  
- Reuse of `output:activate_joint` and `output:treat_core` is valid.  
- `assemble_unit` must be preceded by untested steps (e.g., calibration or shaping).  
- Avoid repeating failed operations (e.g., `assemble_unit` without resolving prerequisites).

## Workflow
1. [reuse skill: form-core-output | when: form_core required | provides: output:form_core]
2. Execute the `assemble_unit` tool at the assembly station.
3. Confirm the production of `output:assemble_unit` via inspection.

## Inputs / Expected Context
- Starting stock with no prior `output:form_core`
- Sufficient work units (1 unit consumed for `form_core`, additional units for `assemble_unit`)
- `output:activate_joint` and `output:treat_core` available

## Verification
Check `available_outputs` after processing to confirm `output:assemble_unit` is present and `output:form_core` is provided by the reused skill.

## Constraints / Guardrails
- Repeating `assemble_unit` after failure will scrap the workpiece.
- Requires no prerequisites beyond the initial stock state and the reused `form_core` operation.
