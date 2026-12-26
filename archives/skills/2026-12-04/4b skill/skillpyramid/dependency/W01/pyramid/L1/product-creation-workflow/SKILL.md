---
name: product-creation-workflow
description: |
  Structured sequential decomposition of tasks to produce qualified products through core processing, joint activation, assembly, calibration, and final packaging.
---

# Product Creation Workflow

## Purpose
Provides a high-level framework for decomposing product creation tasks into standardized, sequential processing steps.

## When to Use
For any product creation task requiring structured, step-by-step processing of core components and assembly.

## Inputs / Expected Context
- Starting materials (core components, joints)
- Target product specifications
- Required outputs for acceptance

## Workflow
1. **Core Processing**: Treat and form core components (treat_core → form_core)
2. **Joint Activation**: Activate and shape joints (activate_joint → shape_joint)
3. **Assembly**: Combine components into unit (assemble_unit)
4. **Calibration**: Prepare fixture for final steps (calibrate_bench)
5. **Finalization**: Tune and package product (tune_unit → package_unit)
6. **Delivery**: Submit for acceptance (deliver)

## Verification
Confirm all required outputs are present in available_outputs and match acceptance criteria.

## Constraints / Guardrails
- Steps must be completed in defined order
- Missing prerequisites result in workflow failure
- All required outputs must be generated for acceptance

## Output
Structured, sequential processing chain producing qualified products through standardized task decomposition.
