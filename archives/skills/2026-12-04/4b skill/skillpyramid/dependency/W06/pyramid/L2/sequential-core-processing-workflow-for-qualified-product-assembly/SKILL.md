---
name: sequential-core-processing-workflow-for-qualified-product-assembly
description: |
  A standardized, fixed-sequence pattern for assembling qualified products through core-processing steps
---

# Sequential Core-Processing Workflow for Qualified Product Assembly  

## Purpose  
Define a reusable schema for assembling qualified products via standardized, sequential tool-use patterns.  

## When to Use  
When a product requires a fixed sequence of core-processing steps to meet acceptance criteria.  

## Inputs / Expected Context  
- Starting stock containing core-processing prerequisites (e.g., treated core, activated joint)  
- Target product qualification requirements  
- Available processing tools (treat_core, form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit)  

## Workflow  
1. Process core components through treat_core → form_core → shape_joint  
2. Assemble unit components using assemble_unit  
3. Calibrate bench via calibrate_bench  
4. Tune unit with tune_unit  
5. Package final product using package_unit  
6. Deliver qualified product via deliver  

## Verification  
Confirm all required outputs (treat_core, form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are present in available_outputs.  

## Constraints / Guardrails  
- Strict sequential dependency between processing steps  
- Single-use processing prevents retries  
- All outputs in acceptance rule must be present for delivery  
- Starting stock must contain required prerequisites  

## Output  
Qualified product assembled through standardized core-processing sequence
