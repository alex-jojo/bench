---
name: product-assembly-delivery-workflow
description: |
  High-level abstraction of sequential prerequisite dependencies in product assembly and delivery
---

# Product Assembly and Delivery Workflow with Sequential Prerequisite Dependencies

## Purpose
Define the overarching structure of a manufacturing process where each processing step is a prerequisite for subsequent steps, forming a linear workflow for product delivery.

## When to Use
When assembling and delivering a product that requires sequential processing steps with strict dependency chains, where each step's output is required for the next step's execution.

## Inputs / Expected Context
- Starting stock with unprocessed workpiece
- Acceptance rules specifying required outputs for delivery
- Tool definitions for all processing steps (treat_core, form_core, shape_joint, etc.)

## Workflow
1. Identify required output for delivery (e.g., product-vela)
2. Execute processing steps in sequence, ensuring each step's output is available before proceeding
3. Verify all intermediate outputs are present via inspection
4. Submit product via finish_work_order or deliver when all acceptance criteria are met

## Verification
- Confirm all required outputs are present in available_outputs
- Ensure no processing steps were repeated (which would scrap the workpiece)
- Validate that all acceptance rule requirements are satisfied

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation scrapps the workpiece
- All outputs in acceptance rules must be explicitly generated
- Steps must be executed in the correct sequence defined by dependencies

## Output
A completed product meeting all acceptance criteria with all required outputs generated in sequential order
