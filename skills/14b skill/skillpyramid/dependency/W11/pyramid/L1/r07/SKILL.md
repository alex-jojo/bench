---
name: dependency-w11-r07
description: |
  Product-Orion Assembly Sequence with Prerequisite Validation
---

# Validate and Execute Product-Orion Assembly Sequence  

## Purpose  
Execute the assembly sequence for `product-orion` while ensuring all prerequisites are validated before each processing step to prevent irreversible failures.  

## When to Use  
When assembling `product-orion` with the confirmed sequence: `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order`, and the starting stock includes `output:activate_joint`.  

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Starting stock containing `output:activate_joint` (implicit prerequisite)  
- No conflicting outputs or prior processing steps that would interfere with the sequence  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing any processing step | provides: prerequisite validation]  
   - Confirm `output:activate_joint` is available in starting stock (implicit prerequisite for product-orion).  
2. Execute **`shape_joint`** (requires no prerequisites, produces `output:shape_joint`).  
3. [reuse skill: validate-processing-prerequisites | when: before `calibrate_bench` | provides: prerequisite validation]  
   - Confirm no missing dependencies for `calibrate_bench`.  
4. Execute **`calibrate_bench`** (requires no prerequisites, produces `output:calibrate_bench`).  
5. [reuse skill: validate-processing-prerequisites | when: before `tune_unit` | provides: prerequisite validation]  
   - Confirm no missing dependencies for `tune_unit`.  
6. Execute **`tune_unit`** (requires no prerequisites, produces `output:tune_unit`).  
7. [reuse skill: validate-processing-prerequisites | when: before submission | provides: final validation]  
   - Confirm all required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`) are present.  
8. Execute **`finish_work_order`** to submit the product.  

## Verification  
- All processing steps (`shape_joint`, `calibrate_bench`, `tune_unit`) executed without redundant operations.  
- `finish_work_order` was called only after prerequisite validation confirmed all required outputs were present.  
- No irreversible failures occurred due to missing prerequisites.  

## Constraints / Guardrails  
- Do not skip prerequisite validation before any processing step, even if the step appears to have no explicit dependencies.  
- Avoid re-executing completed operations (e.g., do not rerun `shape_joint` if `output:shape_joint` is already available).  
- The sequence assumes `output:activate_joint` is already present in starting stock; if missing, prerequisite validation must address this before proceeding.  

## Output  
A confirmed `product-orion` with all required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`) successfully generated and submitted via `finish_work_order`.
