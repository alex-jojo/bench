---
name: sequential-processing-for-product-delivery
description: |
  A high-level framework for executing structured, stepwise processing workflows to produce qualified products through tool-based transformations.
---

# Sequential Processing for Product Delivery  

## Purpose  
A procedural pattern for executing a series of tool-based operations in a fixed order to meet product acceptance criteria, ensuring each step's output is required for the next.  

## When to Use  
When a product requires a sequence of processing steps, each producing an output that is a prerequisite for subsequent operations, and all outputs must be present for final submission.  

## Inputs / Expected Context  
- Starting stock (pre-supplied outputs)  
- Target product acceptance rules (e.g., specific outputs required)  
- Tool availability and work unit constraints  

## Workflow  
1. **Validate Prerequisites**: Confirm all starting stock outputs and required intermediate outputs are available.  
2. **Execute Sequential Steps**: Apply processing tools in the required order, ensuring each output is generated before the next step.  
3. **Verify Outputs**: Confirm all outputs from the acceptance rule are present in `available_outputs`.  
4. **Submit for Delivery**: Use `deliver` or `finish_work_order` only when all required outputs are met.  

## Verification  
- All outputs in the product's acceptance rule are present in `available_outputs`.  
- No missing prerequisites caused irreversible failures (e.g., "missing_processing_prerequisite").  

## Constraints / Guardrails  
- Each processing step is single-use; missing prerequisites permanently invalidate the workpiece.  
- Tool order must align with acceptance rules; reordering may cause failures.  
- Work units are consumed during processing; insufficient units may prevent step execution.  

## Output  
A completed product meeting all acceptance criteria, validated through sequential tool application and final submission.
