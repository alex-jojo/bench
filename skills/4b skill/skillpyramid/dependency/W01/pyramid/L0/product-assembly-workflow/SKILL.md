---
name: product-assembly-workflow
description: |
  Canonical skill for sequential processing of product components through core treatment, forming, joint activation, shaping, assembly, calibration, tuning, and packaging in defined order
---

# Product Assembly Workflow

## Purpose
A structured sequence of processing steps required to produce qualified products, ensuring all intermediate outputs are generated in defined order.

## When to Use
When assembling products that require multiple processing stages, including core treatment, forming, joint activation, shaping, assembly, calibration, tuning, and packaging.

## Inputs / Expected Context
- Starting stock containing core components (form_core, treat_core)
- Available outputs from previous processing steps
- Product acceptance rules requiring all intermediate outputs

## Workflow
1. Process core components in sequence: treat_core → form_core → activate_joint → shape_joint
2. Assemble unit using activated and shaped joint: assemble_unit
3. Calibrate fixture: calibrate_bench
4. Tune assembled unit: tune_unit
5. Package completed unit: package_unit
6. Verify all outputs are present via inspect
7. Submit for acceptance using finish_work_order or deliver

## Verification
- All required outputs must be present in available_outputs
- Episode_completed_operations confirms sequential processing
- Acceptance rules are met through final inspection

## Constraints / Guardrails
- Processing steps are irreversible; repeat attempts scrap workpiece
- Prerequisites must be met in defined order
- Work units are consumed sequentially
- Missing any output invalidates product qualification

## Output
Qualified product meeting all acceptance criteria through sequential processing of required outputs
