---
name: dependency-w06-r16
description: |
  Provisional Skill: Tuning-Station Output Production with Form Core Reuse
---

### Provisional Skill: Tuning-Station Output Production with Form Core Reuse

**Supported Rules:**
- **Prerequisite Dependency:** The `tune_unit` operation requires prior completion of the `assemble_unit` process. This is inferred from the failure at step 4, where `tune_unit` was attempted without `assemble_unit` in available_outputs, leading to irreversible scrapping due to `missing_processing_prerequisite`.
- **Resource Conservation:** The trajectory used 4 calls but failed due to incomplete prerequisites, underscoring the need to prioritize required operations (e.g., `assemble_unit`) before `tune_unit` to avoid scrapping.

**Applicability:**
- **Mandatory Sequence:** To produce `output:tune_unit`, first complete `assemble_unit` (or confirm its availability via `starting_stock`). The observed failure confirms that `tune_unit` cannot be executed without this input.
- **Independent Operations:** Steps like `shape_joint`, `calibrate_bench`, and `form_core` are independent and can be reordered, but they do not satisfy `tune_unit`'s prerequisites.

**Unresolved Cases:**
- **Alternative Prerequisites:** The evidence does not confirm whether other outputs (e.g., `package_unit`, `treat_core`) could satisfy `tune_unit`'s requirements. The system’s fixed acceptance rules for `tune_unit` remain unspecified.
- **Recovery Path:** It is unclear if scrapping could be avoided by reordering steps (e.g., completing `assemble_unit` first) or if the workpiece is irrecoverably invalidated once `tune_unit` fails.

## Workflow
1. [reuse skill: form-core-output | when: core-forming required | provides: output:form_core]
2. Execute the `assemble_unit` tool at the assembly station.
3. Execute the `tune_unit` tool at the tuning station.
4. Confirm the production of `output:tune_unit` via inspection.

## Verification
Check `available_outputs` after processing to confirm `output:tune_unit` is present and `assemble_unit` was successfully completed.

## Constraints / Guardrails
- Single-use operation: Repeating `tune_unit` after completion will scrap the workpiece.
- Requires no prerequisites beyond the initial stock state and successful `assemble_unit` execution.
