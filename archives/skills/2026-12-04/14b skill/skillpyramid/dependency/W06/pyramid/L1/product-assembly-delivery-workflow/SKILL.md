---
name: product-assembly-delivery-workflow
description: |
  High-level pattern for composing core treatment, joint activation, calibration, assembly, tuning, and packaging into a unified product delivery schema
---

# Product Assembly and Delivery Workflow Composition  

## Purpose  
Define the hierarchical composition of lower-level skills required to produce and deliver a finalized product, ensuring all acceptance rules are satisfied through sequential processing of core, joint, and assembly operations.  

## When to Use  
When the target is to deliver a product requiring multiple interdependent processing steps, including core treatment, joint activation, calibration, assembly, tuning, and packaging.  

## Inputs / Expected Context  
- Starting stock must include `output:activate_joint` (pre-activated joint)  
- All intermediate outputs (`form_core`, `shape_joint`, `assemble_unit`, etc.) must be generated through their respective processing tools  

## Workflow  
1. **Core Preparation**:  
   - Execute `treat_core` → `form_core` (if untreated core is present)  
2. **Joint Processing**:  
   - Execute `shape_joint` (requires `output:activate_joint`)  
3. **Assembly Sequence**:  
   - Execute `assemble_unit` (requires all prior core/joint outputs)  
4. **Calibration and Tuning**:  
   - Execute `calibrate_bench` → `tune_unit` (post-assembly calibration)  
5. **Packaging**:  
   - Execute `package_unit` (final preparation for delivery)  
6. **Delivery**:  
   - Submit via `deliver` tool (requires all outputs from steps 1–5)  

## Verification  
- Confirm all outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`  
- Ensure `deliver` tool is called only after all acceptance rules are satisfied  

## Constraints / Guardrails  
- Independent operations (e.g., `calibrate_bench`) can be reordered if dependencies are met, but `deliver` requires all final outputs  
- Processing steps must be completed in logical sequence to avoid irreversible workpiece scrapping  

## Output  
- Delivered product with all required outputs (`treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) validated for acceptance
