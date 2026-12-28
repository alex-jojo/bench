---
name: sequential-core-processing-workflow
description: |
  A high-level pattern for structured, sequential core processing and final product delivery through interdependent steps.
---

# Sequential Core-Processing Workflow

## Purpose
A structured, sequential workflow for transforming raw materials into finished products through core treatment, shaping, calibration, assembly, and packaging.

## When to Use
When a product order requires sequential processing steps with interdependent outputs and final delivery acceptance.

## Inputs / Expected Context
- Starting stock containing core materials (treated_core, formed_core)
- Workpiece with available outputs (activate_joint, shape_joint)
- Acceptance rules defining required outputs for product delivery

## Workflow
1. **Core Preparation**: Treat core material (treat_core) to prepare for forming
2. **Core Formation**: Shape core into final form (form_core)
3. **Joint Activation**: Activate joints (activate_joint)
4. **Joint Shaping**: Shape activated joints (shape_joint)
5. **Bench Calibration**: Calibrate processing fixtures (calibrate_bench)
6. **Unit Assembly**: Assemble core and joint components (assemble_unit)
7. **Unit Tuning**: Adjust finished units (tune_unit)
8. **Final Packaging**: Package completed units (package_unit)
9. **Delivery Submission**: Submit finished product for acceptance (deliver)

## Verification
- All required outputs from acceptance rules are present in available_outputs
- Processing steps are executed in correct sequence
- Final delivery meets product acceptance criteria

## Constraints / Guardrails
- Must follow exact processing order to ensure interdependent outputs
- Missing prerequisites permanently scrap workpiece
- Cannot skip required steps in acceptance rules
- Work units must be available for each processing step

## Output
Completed product meeting all acceptance criteria through sequential processing and final delivery
