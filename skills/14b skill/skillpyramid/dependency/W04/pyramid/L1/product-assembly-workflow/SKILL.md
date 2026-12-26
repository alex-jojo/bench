---
name: product-assembly-workflow
description: |
  High-level abstraction of sequential core/joint processing, assembly, tuning, packaging, and delivery for manufactured products
---

# Product Assembly Workflow

## Purpose
Define the hierarchical sequence of operations required to produce and deliver a qualified manufactured product, from raw material processing to final delivery.

## When to Use
When assembling products that require sequential core/joint treatment, unit assembly, tuning, packaging, and delivery acceptance, with explicit dependencies between steps.

## Inputs / Expected Context
- Starting workpiece with raw material (unprocessed core/joint components)
- Acceptance rules defining required outputs for target product
- Available tools: treat_core, form_core, activate_joint, shape_joint, assemble_unit, tune_unit, package_unit, deliver

## Workflow
1. **Core/ Joint Processing**: Execute treat_core and form_core for core preparation, and activate_joint followed by shape_joint for joint preparation
2. **Assembly**: Run assemble_unit to combine processed core/joint components
3. **Tuning**: Execute tune_unit to finalize unit specifications
4. **Packaging**: Run package_unit to prepare for delivery
5. **Delivery**: Use deliver tool when all acceptance rule outputs are complete

## Verification
Confirm all required outputs are present in available_outputs before submission. Use inspect to validate intermediate steps and dependencies.

## Constraints / Guardrails
- Processing steps are single-use; repeating operations scraps the workpiece
- Assembly/tuning/packaging steps require completion of all prerequisite outputs
- Delivery requires final packaging output and all intermediate steps

## Output
Completed product ready for delivery with all acceptance rule outputs satisfied
