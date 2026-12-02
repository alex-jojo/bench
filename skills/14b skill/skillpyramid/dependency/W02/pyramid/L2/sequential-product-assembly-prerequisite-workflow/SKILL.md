---
name: sequential-product-assembly-prerequisite-workflow
description: |
  High-level framework for product assembly requiring strict sequential dependencies between processing steps
---

# Sequential Product Assembly with Prerequisite-Dependent Workflow

## Purpose  
Define the procedural structure for assembling products through a sequence of interdependent processing steps, where each step's output is required for subsequent operations.  

## When to Use  
When assembling products (e.g., Luma, Nova) that require intermediate outputs (core, joints, calibration) to enable later operations (assembly, tuning, packaging, delivery).  

## Workflow  
1. **Core Preparation**: Execute core-forming and treatment steps (`form_core`, `treat_core`) to generate foundational outputs.  
2. **Joint Processing**: Complete joint-activation and shaping steps (`activate_joint` → `shape_joint`) in sequence to prepare joints.  
3. **Fixture Calibration**: Run `calibrate_bench` to ensure assembly readiness.  
4. **Assembly**: Execute `assemble_unit` after all prerequisites are met.  
5. **Post-Assembly Processing**: Complete tuning (`tune_unit`) and packaging (`package_unit`) in order.  
6. **Submission**: Use `deliver` or `finish_work_order` only after all required outputs are present in available_outputs.  

## Verification  
- Confirm each step's output via `inspect` before proceeding.  
- Ensure all outputs in the product's acceptance rule are present before submission.  

## Constraints / Guardrails  
- Strict sequential dependencies: later steps require prior outputs.  
- Repeating completed operations scrapps the workpiece.  
- Submission requires all outputs in the acceptance rule (e.g., `package_unit` for delivery).  

## Output  
A fully assembled product meeting all acceptance criteria, ready for delivery or local order submission.
