---
name: structured-sequential-product-assembly
description: |
  **High-level abstract skill defining the structured sequential processing chain for product assembly tasks.**
---

# Structured Sequential Product Assembly

## Purpose
A standardized framework for assembling products through sequential processing of core, joint, and calibration steps, culminating in packaging and delivery.

## When to Use
When assembling products requiring core processing (form_core, treat_core), joint shaping (activate_joint, shape_joint), calibration (calibrate_bench), and final packaging (package_unit).

## Inputs / Expected Context
- Pre-existing starting stock outputs (e.g., treat_core, activate_joint)
- Target product type (e.g., product-luma, product-vela)
- Acceptance criteria for the final product

## Workflow
1. **Core Processing**: Execute core-forming (form_core) and core-treatment (treat_core) to generate foundational components.
2. **Joint Shaping**: Activate and shape joints (activate_joint → shape_joint) to create functional connections.
3. **Calibration**: Calibrate fixtures (calibrate_bench) to ensure precision in subsequent steps.
4. **Assembly**: Assemble components (assemble_unit) to integrate core and joint outputs.
5. **Tuning**: Tune the assembled unit (tune_unit) to meet quality specifications.
6. **Packaging**: Package the finished product (package_unit) for delivery.
7. **Delivery**: Submit the packaged product for acceptance via deliver or finish_work_order.

## Verification
- All required outputs for the target product must be present in available_outputs.
- The work order must end with successful submission (task_success: true) after meeting acceptance criteria.

## Constraints / Guardrails
- Processing steps must follow the defined sequence to avoid missing prerequisites.
- Missing any required output invalidates the workpiece and ends the order.
- Independent operations (e.g., calibrate_bench, tune_unit) may be reordered legally if dependencies are met.

## Output
A completed, packaged product that meets the acceptance criteria for its type, with all required processing steps executed in sequence.
