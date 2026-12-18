---
name: dependency-w10-r06
description: |
  Completes the product-vela acceptance workflow by reusing direct tool execution for core/joint preparation and calibration.
---

## Provisional Skill: Product-Vela Acceptance Workflow  
**Supported Rules**:  
1. **Core and Joint Preparation**: The product-vela requires pre-existing components (`output:activate_joint`, `output:form_core`, `output:treat_core`) from starting stock.  
2. **Mandatory Processing Steps**:  
   - `shape_joint` (produces `output:shape_joint`) must precede `assemble_unit` (produces `output:assemble_unit`).  
   - `calibrate_bench` (produces `output:calibrate_bench`) is required to validate assembly alignment.  
3. **Submission**: After completing the above steps, `finish_work_order` submits the product-vela for acceptance.  

## Purpose
Completes the product-vela acceptance workflow by reusing direct tool execution for core/joint preparation and calibration.

## When to Use
When starting_stock contains `output:form_core`, `output:treat_core`, and `output:activate_joint`, and the workflow requires direct tool execution for `shape_joint`, `assemble_unit`, and `calibrate_bench`.

## Inputs / Expected Context
- `output:form_core`, `output:treat_core`, and `output:activate_joint` must be present in starting_stock.
- No intermediate steps are required for tool execution.

## Workflow
1. [reuse skill: execute-tool-directly | when: shape_joint | provides: output:shape_joint]  
2. [reuse skill: execute-tool-directly | when: assemble_unit | provides: output:assemble_unit]  
3. [reuse skill: execute-tool-directly | when: calibrate_bench | provides: output:calibrate_bench]  
4. Run the finish_work_order tool to submit the product-vela for acceptance.

## Verification
Check that `output:shape_joint`, `output:assemble_unit`, and `output:calibrate_bench` are in available_outputs before executing `finish_work_order`.

## Constraints / Guardrails
- Requires all core/joint prerequisites to be in starting_stock; otherwise, the workflow fails.
- Direct tool execution assumes no additional prerequisites beyond starting_stock.

## Output
The product-vela is submitted for acceptance via `finish_work_order`.
