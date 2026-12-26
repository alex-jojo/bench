---
name: sequential-prerequisite-fulfillment-for-product-assembly
description: |
  Abstract pattern for manufacturing workflows requiring ordered output generation and validation
---

# Sequential Prerequisite Fulfillment for Product Assembly  

## Purpose  
Define the structural requirements for manufacturing workflows where outputs must be generated in a specific sequence to satisfy downstream operations and submission criteria.  

## When to Use  
Apply when assembling products that require discrete, ordered processing steps (e.g., core treatment → assembly → calibration → packaging) with strict output dependencies.  

## Inputs / Expected Context  
- Starting stock with partial or no outputs  
- Defined target product acceptance rules (e.g., "product-luma" requiring `form_core`, `assemble_unit`)  
- Available tools for generating required outputs (e.g., `treat_core`, `calibrate_bench`)  

## Workflow  
1. **Identify required outputs** based on target product acceptance rules  
2. **Execute processing steps** in sequence, ensuring each step's prerequisites are met:  
   - Generate foundational outputs (e.g., `treat_core` → `form_core`)  
   - Complete intermediate steps (e.g., `shape_joint` → `calibrate_bench`)  
   - Finalize with packaging/tuning (e.g., `tune_unit` → `package_unit`)  
3. **Validate outputs** through inspection at each step to confirm availability in `available_outputs`  
4. **Submit** via `finish_work_order` or `deliver` only when all required outputs are confirmed  

## Verification  
- Confirm all required outputs are present in `available_outputs`  
- Ensure no redundant or skipped steps that violate dependency chains  
- Validate submission success through `finish_work_order` or `deliver` tool response  

## Constraints / Guardrails  
- Single-use processing: Repeating completed operations scrapps the workpiece  
- Output order matters: Skipping steps or reordering may invalidate downstream operations  
- Resource limits: Work units must suffice for all required steps  

## Output  
A validated product assembly workflow where all required outputs are generated in correct sequence, enabling successful submission via `finish_work_order` or `deliver`.
