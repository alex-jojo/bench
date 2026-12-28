---
name: product-assembly-process
description: |
  High-level framework for assembling a product-vela through sequential tool execution and output validation
---

# Product Assembly Process  

## Purpose  
A structured workflow for executing tool-based processing steps in a defined sequence to generate a product-vela deliverable, ensuring all required outputs meet acceptance criteria.  

## When to Use  
When a work order requires assembling a product-vela via tool-based processing, including core preparation, joint shaping, calibration, assembly, tuning, and packaging.  

## Inputs / Expected Context  
- Starting stock containing prerequisite outputs (e.g., treated_core, activate_joint)  
- Tool definitions specifying output generation rules  
- Acceptance rules requiring all intermediate and final outputs for submission  

## Workflow  
1. **Core Preparation**: Execute `treat_core` → `form_core` to generate treated and formed core outputs.  
2. **Joint Processing**: Run `activate_joint` → `shape_joint` to produce activated and shaped joint outputs.  
3. **Calibration**: Use `calibrate_bench` to validate fixture alignment.  
4. **Assembly**: Complete `assemble_unit` to integrate core and joint components.  
5. **Tuning**: Apply `tune_unit` to finalize product adjustments.  
6. **Packaging**: Run `package_unit` to prepare the product for delivery.  
7. **Submission**: Use `deliver` or `finish_work_order` only when all acceptance rule outputs are present in `available_outputs`.  

## Verification  
- Confirm all required outputs (e.g., assemble_unit, package_unit) are in `available_outputs` before submission.  
- Validate that no irreversible failures (e.g., missing prerequisites) occurred during processing.  

## Constraints / Guardrails  
- Tool execution must follow dependency rules (e.g., `form_core` requires `treat_core`).  
- Missing prerequisites permanently scrap the workpiece and end the order.  
- Submission is valid only when all acceptance rule outputs are fully generated.  

## Output  
A product-vela deliverable meeting all acceptance criteria via sequential tool execution and output validation.
