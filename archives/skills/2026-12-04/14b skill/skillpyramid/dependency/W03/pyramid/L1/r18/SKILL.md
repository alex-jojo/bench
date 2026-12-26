---
name: dependency-w03-r18
description: |
  Verify required outputs for Product-Solis before submission using prerequisite validation
---

# Verify Required Outputs for Product-Solis Before Submission

## Purpose
Ensure all outputs required by the product-solis target acceptance rule are available through prerequisite validation before submission

## When to Use
Before submitting via `finish_work_order` when unmet prerequisites are suspected based on prior operation failures or acceptance rules

## Inputs / Expected Context
- Current available_outputs list
- Product-solis target acceptance rule requirements
- Starting_stock contents
- Episode-completed operations history

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before submission | provides: prerequisite validation]
2. Cross-check validated outputs against product-solis acceptance rule requirements
3. Confirm all required outputs (e.g., assemble_unit, package_unit) are present in available_outputs
4. If all prerequisites are satisfied, proceed with submission; otherwise, reject execution to prevent workpiece scrapping

## Verification
Confirm validation confirmation from prerequisite-validation-for-processing-steps and availability of all product-solis required outputs in available_outputs

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validation confirmation that all product-solis required outputs are available for submission
