---
name: dependency-w05-r10
description: |
  Product Assembly and Delivery Workflow with Prerequisite Validation
---

# Product Assembly and Delivery Workflow with Prerequisite Validation

## Purpose  
Execute a validated sequence of core operations to produce a deliverable product while respecting dependencies and reusing confirmed prerequisites.

## When to Use  
When assembling and delivering a product that requires sequential core operations with prerequisite validation.

## Inputs / Expected Context  
- Starting stock with `output:activate_joint` pre-available  
- Inspection results showing `available_outputs`  
- Target deliverable requiring all outputs from:  
  `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit`  

## Workflow  
[reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
1. **Validate prerequisites** for all core operations via the shared validation skill.  
2. Execute the required processing sequence:  
   - **treat_core** → **form_core** → **shape_joint** → **calibrate_bench** → **assemble_unit** → **tune_unit** → **package_unit**  
   - Independent operations (e.g., `calibrate_bench` and `shape_joint`) may be reordered if prerequisites are met.  
3. **Deliver** the product after all required outputs are confirmed via inspection.  

## Verification  
- Confirm all required outputs are present in `available_outputs` after validation.  
- Ensure no processing steps are repeated or skipped, which would scrap the workpiece.  
- Verify delivery only occurs after all acceptance rules are satisfied.  

## Constraints / Guardrails  
- All core operations must complete before delivery.  
- Reusing confirmed outputs (e.g., `output:activate_joint`) avoids redundant processing.  
- Reordering operations requires explicit prerequisite confirmation.  

## Output  
- A delivered product with all required outputs validated and completed.
