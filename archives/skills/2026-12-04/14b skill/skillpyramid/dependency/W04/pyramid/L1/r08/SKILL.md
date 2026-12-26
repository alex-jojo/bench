---
name: dependency-w04-r08
description: |
  Product Delivery Sequence with core-processing reuse
---

# Product Delivery Sequence

## Purpose
Execute the linear sequence of operations required to produce and deliver a qualified product, relying on pre-requisite core-processing outputs.

## When to Use
When the target is "Produce and deliver one qualified product" and the workpiece already includes `output:calibrate_bench`, `output:form_core`, and `output:treat_core` from prior execution of [reuse skill: core-processing | when: core preparation | provides: core outputs].

## Inputs / Expected Context
- Starting stock with `output:calibrate_bench`
- `output:form_core` and `output:treat_core` provided by [reuse skill: core-processing | when: core preparation | provides: core outputs]

## Workflow
1. Execute `activate_joint` to produce `output:activate_joint`
2. Execute `shape_joint` to produce `output:shape_joint`
3. Execute `assemble_unit` to produce `output:assemble_unit`
4. Execute `tune_unit` to produce `output:tune_unit`
5. Execute `package_unit` to produce `output:package_unit`
6. Submit via `deliver` to complete the product delivery

## Verification
- Confirm all intermediate outputs (`activate_joint`, `shape_joint`, etc.) are present in available_outputs
- Ensure no repeated processing attempts (would scrap workpiece)
- Validate delivery submission completes the order

## Constraints / Guardrails
- Repeating any step (e.g., reactivating the joint) will permanently scrap the workpiece
- Sequence must be followed linearly; reordering steps is unsupported
- Core-processing outputs must be available in starting stock

## Output
- Delivered product with all required outputs validated
