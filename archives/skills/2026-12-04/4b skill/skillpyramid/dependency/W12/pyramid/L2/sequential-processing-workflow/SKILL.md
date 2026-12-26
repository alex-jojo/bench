---
name: sequential-processing-workflow
description: |
  A high-level pattern for executing tool-based product delivery through sequential processing steps.
---

# Sequential Processing Workflow

## Purpose  
A structured approach to applying tools in a fixed order to generate and deliver a qualified product, ensuring all required intermediate outputs are met before final submission.

## When to Use  
- When a product requires a sequence of tool executions to meet acceptance criteria.  
- When delivery depends on completing all required intermediate outputs in order.  
- When tools must be applied in a specific sequence to avoid irreversible failures.  

## Inputs / Expected Context  
- Starting stock with pre-supplied outputs (e.g., treated core, activated joint).  
- Acceptance rules defining required outputs for the target product.  
- Available tools and their dependencies.  

## Workflow  
1. **Execute prerequisite tools** to generate intermediate outputs (e.g., treat_core → form_core → assemble_unit).  
2. **Apply sequential processing steps** in order, ensuring each output is available before the next step (e.g., calibrate_bench → tune_unit → package_unit).  
3. **Verify all required outputs** are present via inspection.  
4. **Submit the final product** using `deliver` or `finish_work_order` after meeting acceptance criteria.  

## Verification  
- Confirm all outputs in the acceptance rule are present in `available_outputs`.  
- Ensure no missing prerequisites caused irreversible failure.  
- Validate submission tool is used only after all steps are completed.  

## Constraints / Guardrails  
- Tools must be applied in the specified order.  
- Missing prerequisites end the work order permanently.  
- No reordering of independent operations unless explicitly allowed.  

## Output  
A qualified product delivered via `deliver` or `finish_work_order`, with all required outputs and acceptance criteria met.
