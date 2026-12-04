---
name: dependency-w10-r19
description: |
  Provisional Skill: **Core-Assembly Sequence for Product-Vela**
---

### Provisional Skill: **Core-Assembly Sequence for Product-Vela**

**Observed Conditions**:  
The trajectory establishes that completing [reuse skill: core-formation-and-assembly-prerequisites | when: core and assembly prerequisites needed | provides: form_core and assemble_unit], `activate_joint`, `assemble_unit`, and `shape_joint` (with `treat_core` preloaded) does **not** satisfy product-vela acceptance rules, as `finish_work_order` failed with `publication_rejected`. These steps generated intermediate outputs but lacked sufficiency for final submission.

**Supported Rules**:  
- **Dependency**: `form_core` and `treat_core` are prerequisites for assembly (both were available at step 1).  
- **Ordering**: Joint-related operations (`activate_joint`, `shape_joint`) precede unit assembly (`assemble_unit`).  
- **Insufficiency**: Four completed steps (4/5 required outputs) were insufficient for product-vela acceptance, implying at least one additional processing step (e.g., `package_unit`, `tune_unit`, or `calibrate_bench`) is required.

**Untested Possibilities**:  
- Whether `package_unit` or `tune_unit` (unexecuted in this trajectory) are required for product-vela.  
- Whether reordering steps (e.g., calibrating the bench first) or combining outputs differently could meet acceptance rules.  

**Evidence-Ruled-Out Cases**:  
- The assumption that [reuse skill: core-formation-and-assembly-prerequisites | when: core and assembly prerequisites needed | provides: form_core and assemble_unit] and `activate_joint`, `shape_joint` alone suffice for product-vela is invalid.  
- Repeating completed operations (e.g., re-running `form_core`) would scrap the workpiece, as per the "single-use processing" rule.  

**Alternative Explanations**:  
The missing output could be a derived product (e.g., `output:package_unit`) or a calibration step (e.g., `output:calibrate_bench`). Without explicit acceptance rules, the exact requirement remains unresolved.

--- SKILL 2 ---
name: core-formation-and-assembly-prerequisites
description: Prepare foundational core and assembly outputs required for product workflows

# Core Formation and Assembly Prerequisites

## Purpose
Provide the essential `output:form_core` and `output:assemble_unit` outputs needed as prerequisites for product assembly, delivery, and other dependent workflows.

## When to Use
When any product or delivery workflow requires `output:form_core` and `output:assemble_unit` as foundational steps, regardless of higher-level product-specific logic.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. Run `form_core` tool to produce `output:form_core`
2. Run `assemble_unit` tool to produce `output:assemble_unit`

## Verification
- Confirm both `output:form_core` and `output:assemble_unit` are present in `available_outputs` after execution
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- These steps must be completed in sequence (form_core first)
- Cannot be skipped or reordered within this atomic capability
- Only applicable when these outputs are explicitly required by downstream workflows

## Output
- `output:form_core` (formed core)
- `output:assemble_unit` (assembly-station output)
