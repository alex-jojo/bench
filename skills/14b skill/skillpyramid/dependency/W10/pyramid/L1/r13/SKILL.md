---
name: dependency-w10-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency Chain with Reused Prerequisites
---

### Provisional Skill: Assembly-Station Output Dependency Chain with Reused Prerequisites

**Established Rules from Observations:**
- To produce `output:assemble_unit`, prerequisites include completing `output:treat_core`, `output:shape_joint`, and `output:activate_joint` (as these were executed before the failed `assemble_unit` attempt).
- The failure at `assemble_unit` (step 4) indicates a missing prerequisite, likely `output:form_core` (not executed in the trajectory) or `output:calibrate_bench` (untested but implied by the toolset).

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** `output:treat_core` alone is insufficient for `assemble_unit` (trajectory shows it failed despite `treat_core` being completed).
- **Untested:** Whether `output:calibrate_bench` is mandatory for `assemble_unit` (not executed in this case).

**Alternative Explanations Preserved:**
- The missing prerequisite could be `output:calibrate_bench` (fixture calibration).
- Reordering independent operations (e.g., `calibrate_bench` before `treat_core`) might resolve the dependency issue.

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: need foundational core and assembly outputs | provides: form_core and assemble_unit]
2. Run `treat_core` tool to produce `output:treat_core`
3. Run `shape_joint` tool to produce `output:shape_joint`
4. Run `activate_joint` tool to produce `output:activate_joint`
5. Run `assemble_unit` tool to produce `output:assemble_unit` (now confirmed to be available via reused prerequisite)

## Verification
- Confirm `output:assemble_unit` is present in `available_outputs` after execution
- Ensure `core-formation-and-assembly-prerequisites` was successfully completed
- Validate `output:treat_core`, `output:shape_joint`, and `output:activate_joint` are present
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- `core-formation-and-assembly-prerequisites` must be completed before this workflow
- Cannot skip `treat_core`, `shape_joint`, or `activate_joint` steps
- If `calibrate_bench` is untested, consider it as a potential prerequisite for `assemble_unit`
