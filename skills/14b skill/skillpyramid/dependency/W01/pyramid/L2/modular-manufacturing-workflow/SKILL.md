---
name: modular-manufacturing-workflow
description: |
  High-level pattern for product assembly and delivery through sequential tool execution with output dependencies
---

# Modular Manufacturing Workflow for Product Assembly and Delivery  

## Purpose  
Define a reusable framework for assembling products by decomposing into core processing, joint preparation, assembly, calibration, tuning, packaging, and submission steps, with explicit output dependencies and validation  

## When to Use  
When the target is a product requiring sequential processing of core, joint, and assembly components with output dependency chains, and delivery acceptance requires all required outputs  

## Inputs / Expected Context  
- Starting stock with pre-existing components (e.g., `output:activate_joint`, `output:treat_core`)  
- Target output specifying the final product (e.g., `product-nova`, `product-luma`)  
- Tool execution permissions for core treatment, joint shaping, assembly, calibration, tuning, and packaging  

## Workflow  
1. **Core Processing**: Execute `treat_core` → `form_core` (if required) to prepare core components  
2. **Joint Preparation**: Execute `activate_joint` → `shape_joint` to prepare joints  
3. **Assembly Sequence**: Execute `assemble_unit` after validating core/joint prerequisites  
4. **Calibration**: Execute `calibrate_bench` to ensure fixture readiness  
5. **Tuning**: Execute `tune_unit` after assembly validation  
6. **Packaging**: Execute `package_unit` after confirming `assemble_unit` and `tune_unit` outputs  
7. **Submission**: Use `finish_work_order` or `deliver` based on product-specific acceptance rules, ensuring all required outputs are available  

## Verification  
- All required outputs (core, joint, assembly, calibration, tuning, packaging) are confirmed in `available_outputs`  
- Prerequisite validation steps succeed before dependent operations  
- Submission tool (`finish_work_order`/`deliver`) completes without errors  

## Constraints / Guardrails  
- Processing steps are single-use; repeating operations scrapps the workpiece  
- Output dependencies must be strictly followed (e.g., `assemble_unit` requires `form_core` and `shape_joint`)  
- Submission must occur only when all acceptance rule outputs are present  

## Output  
A qualified product meeting all acceptance criteria, with all required outputs (`output:treat_core`, `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) and validated submission via `finish_work_order` or `deliver`
