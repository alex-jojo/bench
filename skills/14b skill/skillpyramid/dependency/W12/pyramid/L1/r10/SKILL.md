---
name: dependency-w12-r10
description: |
  Product Delivery Sequence with Reused Core Treatment and Joint Activation
---

# Product Delivery Sequence with Reused Core Treatment and Joint Activation

## Purpose
Execute a validated product delivery workflow that leverages shared atomic operations for core treatment and joint activation, ensuring all prerequisite dependencies are satisfied before final delivery.

## When to Use
When delivering a qualified product that requires sequential processing of core treatment, joint activation, and dependent operations, with the starting stock already containing `output:activate_joint`.

## Inputs / Expected Context
- Starting stock must include `output:activate_joint`
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core treatment required | provides: treated core and activated joint]
2. Execute `shape_joint` to produce `output:shape_joint` (joint shaping)
3. Run `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)
4. Execute `tune_unit` to produce `output:tune_unit` (unit tuning)
5. Run `form_core` to produce `output:form_core` (core formation)
6. Execute `assemble_unit` to produce `output:assemble_unit` (unit assembly)
7. Run `package_unit` to produce `output:package_unit` (unit packaging)
8. Submit via `deliver` tool to complete product delivery

## Verification
- Confirm availability of all required outputs: `output:treat_core`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:form_core`, `output:assemble_unit`, `output:package_unit`
- Ensure no processing errors or workpiece scrapping during execution
- Validate that `output:activate_joint` is already present in starting stock

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
- `output:activate_joint` must be present in starting stock; attempting to regenerate it would cause duplication and potential failure

## Output
- `output:package_unit` (final packaged unit)
- All intermediate outputs required by product acceptance rules
- Successful delivery via `deliver` tool with full acceptance
