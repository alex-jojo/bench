---
name: product-delivery-validation-schema
description: |
  High-level framework for validating deliverables through full output fulfillment across work orders
---

# Product Delivery Validation Schema  

## Purpose  
A deliverable must satisfy all outputs in its acceptance rule to be accepted, ensuring completeness and compliance with target specifications.  

## When to Use  
For product-orion and delivery orders requiring all outputs in the target’s acceptance rule.  

## Inputs / Expected Context  
- Target acceptance rule (e.g., `output:assemble_unit`, `output:package_unit`)  
- Available outputs from processing steps  
- Work order submission tool (e.g., `deliver`, `finish_work_order`)  

## Workflow  
1. Execute required processing steps to generate all outputs in the acceptance rule.  
2. Verify that all outputs are present in `available_outputs` via `inspect`.  
3. Submit the product using the designated submission tool (`deliver` or `finish_work_order`).  

## Verification  
- All outputs in the acceptance rule must be in `available_outputs` at submission.  
- `inspect` confirms no missing prerequisites or incomplete processing.  

## Constraints / Guardrails  
- Missing any output in the acceptance rule permanently fails the work order.  
- Repeating completed operations or missing prerequisites scraps the workpiece.  
- Submission is only valid when all required outputs are explicitly fulfilled.  

## Output  
Successful submission of the deliverable after all acceptance rule outputs are met.
