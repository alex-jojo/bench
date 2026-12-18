---
name: dependency-w10-r19
description: |
  Ensures product acceptance by validating required outputs before submission
---

### Provisional Skill: Product Acceptance via Required Output Completion  
**Supported Rules:**  
- A product-vela deliverable requires all outputs in its acceptance rule to be completed.  
- The `finish_work_order` tool must be used only when the workpiece meets the target, i.e., all required outputs (including `product-vela`) are present.  
- The `treat_core` output is already in starting_stock, so it does not need reprocessing.  

**Observations:**  
- The trajectory completed 4 outputs (`form_core`, `activate_joint`, `assemble_unit`, `shape_joint`) but failed to submit.  
- The terminal cause was `publication_rejected`, indicating the submission tool (`finish_work_order`) was used before all required outputs were fulfilled.  
- The `product-vela` output is not explicitly produced by any tool in the trajectory, suggesting it may depend on untested steps (e.g., `package_unit`, `tune_unit`, or a missing dependency).  

**Unresolved Cases:**  
- The exact acceptance rule for `product-vela` is unclear. It may require additional steps (e.g., calibration, tuning, or packaging) not executed in this trajectory.  
- The `deliver` tool was not used, which might be necessary for delivery orders instead of `finish_work_order`.  

**Alternative Explanations:**  
- The failure could stem from an incomplete sequence of operations (e.g., missing `calibrate_bench` or `tune_unit`).  
- The `product-vela` requirement might implicitly depend on the `assemble_unit` and `shape_joint` outputs, but this is unconfirmed.  

**Applicability:**  
This skill applies to work orders requiring explicit output validation before submission. It does not establish an "always" rule but highlights the necessity of aligning completed outputs with the target's acceptance criteria.

## Purpose
Validates required outputs before submission to ensure deliverable acceptance criteria are met.

## When to Use
When verifying all required outputs (including `product-vela`) are present in available_outputs before using `finish_work_order`.

## Inputs / Expected Context
- Available_outputs containing all required deliverable outputs
- Workpiece state meeting target acceptance rules

## Workflow
1. [reuse skill: execute-tool-directly | when: prerequisite in starting_stock | provides: direct tool execution]
2. Verify all required outputs (including `product-vela`) are present in available_outputs.
3. Use `finish_work_order` only when all acceptance criteria are met.

## Verification
Check that all required outputs are in available_outputs and match the target's acceptance rule.

## Constraints / Guardrails
- Requires prerequisite to be in starting_stock; otherwise, operation fails.
- Cannot execute tools requiring additional steps beyond starting_stock.
- Must specify exact tool name and output.
- Submission tool (`finish_work_order`) can only be used when all acceptance rule outputs are explicitly validated.
