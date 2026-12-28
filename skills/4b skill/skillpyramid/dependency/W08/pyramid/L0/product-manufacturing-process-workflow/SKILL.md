---
name: product-manufacturing-process-workflow
description: |
  A canonical sequential workflow for manufacturing products through core treatment, formation, joint shaping, assembly, calibration, tuning, packaging, and final delivery.
---

# Product Manufacturing Process-Workflow  

## Purpose  
A high-level abstraction of the sequential processing steps required to manufacture a product, ensuring all dependent operations are completed in order to meet delivery acceptance criteria.  

## When to Use  
When a product requires core treatment, core formation, joint shaping, unit assembly, fixture calibration, unit tuning, packaging, and final delivery as per acceptance rules.  

## Inputs / Expected Context  
- Starting stock containing `output:treat_core`, `output:activate_joint`, and `output:shape_joint`  
- Availability of processing tools: `treat_core`, `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, `deliver`  

## Workflow  
1. **Treat Core**: Use `treat_core` to process the core (pre-supplied `output:treat_core` is optional).  
2. **Form Core**: Execute `form_core` when `output:treat_core` is available.  
3. **Shape Joint**: Run `shape_joint` after `output:activate_joint` is present.  
4. **Activate Joint**: Use `activate_joint` to generate `output:activate_joint`.  
5. **Assemble Unit**: Complete `assemble_unit` after `form_core` and `shape_joint` are processed.  
6. **Calibrate Bench**: Execute `calibrate_bench` following assembly.  
7. **Tune Unit**: Run `tune_unit` after calibration and assembly.  
8. **Package Unit**: Use `package_unit` to finalize the product.  
9. **Deliver**: Submit via `deliver` when all outputs meet acceptance rules.  

## Verification  
- Confirm all outputs (`output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are present in `available_outputs`.  
- Ensure `deliver` is triggered only when all acceptance criteria are met.  

## Constraints / Guardrails  
- Single-use processing: No reprocessing of already completed outputs (e.g., `treat_core`).  
- Dependency chain: Each step must follow its prerequisite (e.g., `form_core` requires `treat_core`).  
- No shortcuts: All steps in the workflow are required for final delivery.  

## Output  
A fully manufactured product with all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and pre-supplied starting stock items (`treat_core`, `activate_joint`, `shape_joint`), ready for delivery.
