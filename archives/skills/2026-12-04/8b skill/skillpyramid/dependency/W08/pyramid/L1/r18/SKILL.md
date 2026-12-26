---
name: dependency-w08-r18
description: |
  Sequential Processing for Product Nova with Core Assembly
---

### Sequential Processing for Product Nova with Core Assembly  
**Purpose**: Execute core and joint preparation steps, followed by assembly and calibration to produce `product-nova`.  
**When to Use**: When the target is `product-nova` and starting_stock includes `form_core`, `activate_joint`.  

## Inputs / Expected Context  
- Starting stock may contain `form_core` and `activate_joint` (optional).  
- No prerequisites required for direct production of `treat_core` via `treat-core-production`.  

## Workflow  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
3. Run `calibrate_bench` to produce `output:calibrate_bench`.  
4. Run `tune_unit` to produce `output:tune_unit`.  
5. Run `package_unit` to produce `output:package_unit`.  
6. Submit via `finish_work_order` when all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are confirmed.  

## Verification  
- Confirm `treat_core` and `assemble_unit` are available via inspection before proceeding.  
- Validate all outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present before submission.  

## Constraints / Guardrails  
- Reusing `treat-core-production` ensures `treat_core` is produced without redundant steps.  
- Reusing `dependency-w08-r05` ensures `assemble_unit` is produced without redundant steps.  
- Missing any post-assembly steps (e.g., `tune_unit`) will fail delivery.  
- Repeating `treat_core`, `assemble_unit`, or `calibrate_bench` scraps the workpiece.  

## Output  
- `product-nova` acceptance rule satisfied with all required outputs.
