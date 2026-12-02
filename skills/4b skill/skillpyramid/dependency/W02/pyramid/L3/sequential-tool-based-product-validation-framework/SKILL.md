---
name: sequential-tool-based-product-validation-framework
description: |
  A high-level framework for orchestrating tool-based product validation through ordered processing steps, ensuring all required outputs are generated and submitted for acceptance.
---

# Sequential Tool-Based Product Validation Framework  

## Purpose  
A structured workflow for validating products via sequential tool application, ensuring all required outputs are generated and submitted for acceptance.  

## When to Use  
When a work order requires validating a product through sequential tool application (e.g., treat_core → form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit) to meet acceptance criteria.  

## Inputs / Expected Context  
- Starting stock containing preprocessed outputs (e.g., `treat_core`, `form_core`).  
- Acceptance rules specifying required outputs (e.g., `assemble_unit`, `package_unit`).  

## Workflow  
1. **Ordered Tool Execution**: Apply tools in sequence (e.g., `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`).  
2. **Output Validation**: Inspect available outputs to confirm all required steps are completed.  
3. **Submission**: Use `finish_work_order` or `deliver` to submit the product for acceptance once all outputs meet the target.  

## Verification  
- All required outputs from the acceptance rule must be present in `available_outputs`.  
- No redundant or missing steps in the tool sequence (e.g., `form_core` must precede `activate_joint`).  

## Constraints / Guardrails  
- Tools must be executed in the specified order to avoid invalid dependencies.  
- Repeating completed operations scraps the workpiece.  
- Missing any required output (e.g., `package_unit`) results in rejection.  

## Output  
A validated product ready for submission, meeting all acceptance criteria through sequential processing and tool application.
