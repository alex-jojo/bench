---
name: sequential-assembly-process-for-product-manufacturing
description: |
  A standardized workflow for product assembly involving sequential processing steps, prerequisite outputs, and final delivery/acceptance.
---

# Sequential Assembly Process for Product Manufacturing  

## Purpose  
A high-level task schema for executing ordered processing steps to produce a product, ensuring all intermediate outputs are generated before final submission.  

## When to Use  
- When a product requires multiple sequential processing stages.  
- When acceptance criteria depend on cumulative outputs from preceding steps.  
- When delivery requires validation of all intermediate and final results.  

## Inputs / Expected Context  
- Starting stock containing pre-supplied outputs.  
- Acceptance rules defining required outputs for completion.  
- Available tools for processing steps (e.g., treat_core, form_core, assemble_unit).  

## Workflow  
1. **Initialize**: Start with pre-supplied or generated outputs from starting stock.  
2. **Execute Sequential Steps**: Perform processing tools in order, ensuring each step’s output is available before the next.  
   - Example: `treat_core` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.  
3. **Validate**: Confirm all required outputs are present via inspection or acceptance checks.  
4. **Submit**: Use `deliver` or `finish_work_order` to end the order once all criteria are met.  

## Verification  
- All outputs in the product’s acceptance rule must be present in `available_outputs`.  
- No missing prerequisites or reprocessing of completed steps.  
- Final submission occurs only after all required outputs are validated.  

## Constraints / Guardrails  
- Processing steps must follow the specified order; reordering is legally allowed but not required.  
- Reusing completed operations (e.g., reprocessing `treat_core` after it’s already available) is invalid.  
- Starting stock outputs are pre-available and do not require tool execution unless explicitly needed.  

## Output  
A completed product meeting all acceptance criteria, validated through sequential processing and final submission.
