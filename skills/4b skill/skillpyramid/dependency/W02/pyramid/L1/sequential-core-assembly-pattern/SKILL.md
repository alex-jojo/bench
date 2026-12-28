---
name: sequential-core-assembly-pattern
description: |
  A high-level abstraction for composing core-forming and assembly workflows across product deliverables, emphasizing sequential processing and toolchain dependencies.
---

# Sequential Core-Assembly Workflow Pattern  

## Purpose  
A high-level abstraction for composing core-forming and assembly workflows across product deliverables, emphasizing sequential processing and toolchain dependencies.  

## When to Use  
When a product requires core processing (treat_core → form_core → shape_joint) followed by assembly (assemble_unit → tune_unit → package_unit), with optional intermediate steps (e.g., calibrate_bench) and variable output requirements.  

## Inputs / Expected Context  
- Starting stock containing core components (e.g., treat_core, form_core)  
- Target product type (e.g., product-nova, product-luma, delivery)  
- Available tools: treat_core, form_core, shape_joint, assemble_unit, tune_unit, package_unit, calibrate_bench  

## Workflow  
1. **Core Processing**: Execute treat_core → form_core → shape_joint sequentially, reusing pre-supplied outputs.  
2. **Assembly**: Run assemble_unit → tune_unit → package_unit in order, with calibrate_bench as an optional intermediate step.  
3. **Submission**: Use finish_work_order or deliver based on target acceptance rules, ensuring all required outputs are present.  

## Verification  
- All required outputs for the target are generated (e.g., shape_joint for joint-based products, assemble_unit for assembly-based products).  
- No missing prerequisites in the sequence (e.g., shape_joint requires activated_joint).  

## Constraints / Guardrails  
- Core steps (treat_core → form_core → shape_joint) must precede assembly steps.  
- Assembly steps (assemble_unit → tune_unit → package_unit) require sequential execution.  
- Product-specific acceptance rules may add or remove steps (e.g., delivery requires package_unit).  

## Output  
A completed product deliverable (e.g., product-nova, product-luma, delivery) validated through sequential toolchain processing.
