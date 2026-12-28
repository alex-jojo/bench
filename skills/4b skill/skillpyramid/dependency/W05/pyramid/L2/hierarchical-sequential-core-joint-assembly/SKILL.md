---
name: hierarchical-sequential-core-joint-assembly
description: |
  A structured workflow for assembling complex products via sequential processing of core and joint operations, followed by calibration, tuning, and packaging to meet product acceptance criteria.
---

# Hierarchical Sequential Core-Joint Assembly

## Purpose
A high-level framework for staged product assembly involving core and joint processing, calibration, tuning, and packaging to satisfy acceptance rules.

## When to Use
Tasks requiring sequential core/joint operations, calibration, tuning, and packaging to produce qualified products.

## Inputs / Expected Context
- Starting stock with pre-processed materials (e.g., treated core, activated joint)
- Acceptance rules specifying required outputs for each stage
- Available work units and tool resources

## Workflow
1. **Core Preparation**: Process raw materials into treated/core via `treat_core`.
2. **Core Formation**: Shape treated/core into formed/core via `form_core`.
3. **Joint Shaping**: Create shaped/joint from activated/joint via `shape_joint`.
4. **Assembly**: Combine core/joint components via `assemble_unit`.
5. **Calibration**: Ensure dimensional accuracy via `calibrate_bench`.
6. **Tuning**: Finalize product performance via `tune_unit`.
7. **Packaging**: Prepare product for delivery via `package_unit`.

## Verification
- All required outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) must be present in `available_outputs`.
- Final `deliver` tool must be executed after all stages complete.

## Constraints / Guardrails
- Processing steps are irreversible; skipping/reordering invalidates the workpiece.
- Each stage depends on predecessor completion.
- Resource constraints (work units) must support all required operations.

## Output
A fully assembled, calibrated, and packaged product meeting all acceptance criteria for delivery.
