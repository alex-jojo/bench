---
name: product-creation-pattern
description: |
  A standardized workflow pattern for sequential product creation through core processing, joint shaping, assembly, and packaging in manufacturing environments.
---

# Product Creation Pattern

## Purpose
A reusable abstraction for composing products through sequential execution of core preparation, joint processing, unit assembly, and final packaging steps.

## When to Use
When implementing tasks requiring multi-stage manufacturing processes with core treatment, joint activation, unit assembly, and packaging as core operations.

## Inputs / Expected Context
- Starting stock with pre-processed materials (e.g., treated core, calibrated fixture)
- Required outputs from prior processing steps (e.g., form_core, activate_joint)
- Acceptance criteria for final product delivery

## Workflow
1. **Core Preparation**: Execute core treatment (treat_core) and core forming (form_core) to prepare foundational components.
2. **Joint Processing**: Activate joints (activate_joint) and shape them (shape_joint) to create functional connections.
3. **Unit Assembly**: Assemble components (assemble_unit) using calibrated fixtures and treated cores.
4. **Final Packaging**: Package completed units (package_unit) to meet delivery specifications.
5. **Delivery Submission**: Use deliver/finish_work_order to submit the product for acceptance when all required outputs are present.

## Verification
- Confirm all required outputs (e.g., form_core, activate_joint, assemble_unit) are generated through sequential processing.
- Validate that no prerequisites are missing, as missing inputs permanently scrap the workpiece.
- Ensure final submission occurs only when all acceptance criteria are met.

## Constraints / Guardrails
- Processing steps are single-use; repeating completed operations results in workpiece scrapping.
- Missing prerequisites (e.g., untreated core, unshaped joint) prevent progress and trigger terminal failures.
- Acceptance criteria must include all required outputs from the target product's specifications.

## Output
A completed product ready for delivery, composed through sequential execution of core processing, joint shaping, assembly, and packaging steps.
