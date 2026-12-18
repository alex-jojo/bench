---
name: dependency-w10-r05
description: |
  Core Formation and Assembly for Product-Luma Acceptance
---

## Purpose
Executes core formation and assembly steps required for product-luma acceptance using direct tool execution when prerequisites are met.

## When to Use
When the starting_stock contains treat_core and the workflow requires forming the core and assembling the unit before submission.

## Inputs / Expected Context
- Starting_stock must include treat_core.
- The workpiece must require core formation and assembly as part of its acceptance criteria.

## Workflow
1. [reuse skill: execute-tool-directly | when: treat_core is in starting_stock | provides: form_core output]
2. [reuse skill: execute-tool-directly | when: form_core is in available_outputs | provides: assemble_unit output]
3. Run `finish_work_order` to submit the product-luma for acceptance.

## Verification
Check that form_core and assemble_unit outputs are available in available_outputs before submission.

## Constraints / Guardrails
- Requires treat_core in starting_stock; otherwise, this operation is invalid.
- The sequence form_core → assemble_unit is mandatory for product-luma acceptance.

## Output
The assembled unit output required for product-luma submission.
