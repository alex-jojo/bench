---
name: product-assembly-delivery-workflow
description: |
  High-level workflow for sequential product assembly and delivery with interdependent processing steps
---

# Product Assembly and Delivery Workflow

## Purpose
Orchestrate sequential processing steps with prerequisites, resource constraints, and acceptance rules to manufacture and deliver a product.

## When to Use
When assembling a product requiring core treatment, joint activation, calibration, assembly, tuning, packaging, and delivery, with strict dependencies between steps and acceptance rules for final submission.

## Inputs / Expected Context
- Starting stock with raw materials or pre-processed components
- Defined target output (e.g., product-nova, deliverable package)
- Available tools: treat_core, form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, deliver

## Workflow
1. **Core Preparation**: Treat and form core components (treat_core → form_core) as prerequisites for structural assembly.
2. **Joint Processing**: Activate and shape joints (activate_joint → shape_joint) to enable assembly.
3. **Structural Assembly**: Assemble units (assemble_unit) after core and joint preparation.
4. **Fixture Calibration**: Calibrate fixtures (calibrate_bench) to ensure alignment for tuning.
5. **Final Tuning**: Tune assembled units (tune_unit) post-calibration.
6. **Packaging**: Package the tuned product (package_unit) as a delivery prerequisite.
7. **Delivery**: Submit via deliver tool only after all required outputs are available and acceptance rules are satisfied.

## Verification
- Confirm all required outputs (e.g., treat_core, form_core, assemble_unit, package_unit) are present via inspection.
- Ensure no repeated operations are attempted (reprocessing scraps the workpiece).
- Validate submission via deliver tool only after all acceptance rules are met.

## Constraints / Guardrails
- Strict sequential dependencies: later steps require prior outputs (e.g., form_core requires treat_core).
- No reprocessing of completed steps (avoids irreversible workpiece scrapping).
- Resource constraints: work units are consumed per operation; insufficient units block execution.

## Output
A fully assembled and packaged product meeting all acceptance rules for delivery, with all intermediate processing steps completed in the correct sequence.
