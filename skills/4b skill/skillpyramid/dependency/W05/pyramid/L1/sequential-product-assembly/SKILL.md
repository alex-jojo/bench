---
name: sequential-product-assembly
description: |
  Hierarchical sequential processing of core and joint operations for complex product assembly, including calibration, tuning, and packaging as required by acceptance rules
---

# Sequential Product Assembly

## Purpose
A structured workflow for assembling complex products via sequential processing of core and joint operations, followed by calibration, tuning, and packaging to meet product acceptance criteria.

## When to Use
Tasks requiring staged processing of cores and joints, followed by assembly, calibration, tuning, and packaging to meet product acceptance criteria.

## Inputs / Expected Context
- Starting stock with pre-processed materials (e.g., treated core, activated joint)
- Acceptance rules specifying required outputs for each stage
- Available work units and tool resources

## Workflow
1. **Core Preparation**: Execute `treat_core` to process raw materials into treated core.
2. **Core Formation**: Apply `form_core` to shape the treated core into a formed core.
3. **Joint Shaping**: Use `shape_joint` to create the required shaped joint from activated joint.
4. **Assembly**: Run `assemble_unit` to combine core and joint components.
5. **Calibration**: Perform `calibrate_bench` to ensure dimensional accuracy.
6. **Tuning**: Execute `tune_unit` to finalize product performance characteristics.
7. **Packaging**: Complete `package_unit` to prepare the product for delivery.

## Verification
- All required outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) must be present in `available_outputs`.
- The final `deliver` tool must be successfully executed after all stages are completed.

## Constraints / Guardrails
- Processing steps are irreversible; skipping or reordering steps invalidates the workpiece.
- Each stage depends on the successful completion of its predecessor.
- Resource constraints (work units) must be sufficient for all required operations.

## Output
A fully assembled, calibrated, and packaged product meeting all acceptance criteria for delivery.
