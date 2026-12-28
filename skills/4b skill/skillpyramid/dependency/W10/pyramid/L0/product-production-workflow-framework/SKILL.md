---
name: product-production-workflow-framework
description: |
  A reusable framework for manufacturing products via dependent tool-use sequences, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.
---

# Product Production Workflow Framework  

## Purpose  
A high-level abstraction of standardized product manufacturing through sequential processing stages, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.  

## When to Use  
When producing any product that requires core treatment/forming, joint activation/shaping, assembly, calibration, tuning, and packaging in a dependent workflow.  

## Inputs / Expected Context  
- Starting stock with pre-processed core (treated/core) and joint (activated/shape) outputs.  
- Workpiece with available tools and work units.  
- Target product acceptance rules requiring all outputs from the acceptance rule.  

## Workflow  
1. **Core Processing**: Execute `treat_core` or `form_core` to generate treated/formed core.  
2. **Joint Processing**: Run `activate_joint` or `shape_joint` to produce activated/shaped joint.  
3. **Assembly**: Use `assemble_unit` to combine core and joint into a unit.  
4. **Calibration**: Run `calibrate_bench` to ensure fixture readiness.  
5. **Tuning**: Execute `tune_unit` to finalize adjustments.  
6. **Packaging**: Use `package_unit` to prepare for delivery.  
7. **Delivery**: Submit via `deliver` only when all acceptance rule outputs are validated.  

## Verification  
- Confirm all outputs in the product’s acceptance rule are present in `available_outputs`.  
- Validate sequential processing steps were completed without missing prerequisites.  
- Ensure `deliver` or `finish_work_order` is triggered only when final outputs meet criteria.  

## Constraints / Guardrails  
- Steps must follow the defined order; reordering invalidates dependencies.  
- Missing prerequisites (e.g., untreated core, unshaped joint) prevent downstream steps.  
- Work units and tool availability must support all required processing.  

## Output  
A completed product meeting all acceptance rule outputs, ready for delivery via `deliver` or `finish_work_order`.
