---
name: sequential-product-delivery-pipeline
description: |
  High-level abstraction of a product delivery workflow requiring sequential processing with prerequisite dependencies and final submission.
---

# Sequential Product Delivery Pipeline  

## Purpose  
A standardized process pattern for product delivery, emphasizing sequential processing with prerequisite dependencies and final submission via legal tools.  

## When to Use  
- When a product delivery order requires a chain of outputs (e.g., form_core → assemble_unit → package_unit).  
- When starting stock contains pre-processed outputs that can be reused as inputs.  
- When all required outputs in the acceptance rule must be present for submission.  

## Inputs / Expected Context  
- Starting stock with pre-processed outputs (e.g., treat_core, activated_joint).  
- Tool definitions for sequential processing steps (e.g., form_core, assemble_unit, package_unit).  
- Acceptance rules requiring all outputs in the target (e.g., product-orion).  

## Workflow  
1. **Prerequisite Check**: Verify all required inputs are available (e.g., treat_core for form_core).  
2. **Sequential Processing**: Execute steps in order, reusing available outputs where possible (e.g., form_core → assemble_unit → package_unit).  
3. **Dependency Validation**: Ensure each step’s output is present before proceeding to the next.  
4. **Final Submission**: Use `finish_work_order` or `deliver` only when all required outputs are confirmed in `available_outputs`.  

## Verification  
- Confirm all outputs in the target’s acceptance rule are present in `available_outputs`.  
- Validate that no step was reprocessed after completion (single-use constraint).  
- Ensure submission tools (e.g., `finish_work_order`) are called only when prerequisites are fully met.  

## Constraints / Guardrails  
- **Single-Use Processing**: Repeating completed operations scrapes the workpiece.  
- **Prerequisite Chain**: Missing inputs in the dependency chain invalidate the workflow.  
- **Starting Stock Reuse**: Pre-processed outputs can be reused as inputs but not reprocessed.  
- **Submission Rules**: Legal tools (e.g., `finish_work_order`) are required for final acceptance.  

## Output  
A qualified product delivery with all required outputs in the target’s acceptance rule, finalized via legal submission.
