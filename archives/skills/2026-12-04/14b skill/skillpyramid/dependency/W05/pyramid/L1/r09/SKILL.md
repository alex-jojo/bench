---
name: dependency-w05-r09
description: |
  Product Delivery Workflow with Prerequisite Validation
---

# Product Delivery Workflow with Prerequisite Validation

## Purpose  
Ensure sequential completion of required outputs in a dependency-ordered workflow for product delivery, delegating prerequisite validation to a shared atomic skill.

## When to Use  
When delivering a product that requires sequential processing of outputs (e.g., `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`) after validating prerequisites via the shared `core-formation-prerequisite-validation` skill.

## Inputs / Expected Context  
- Starting_stock containing `output:activate_joint` and `output:treat_core`  
- Available_outputs from inspection  
- Target operation (e.g., `deliver`)  
- Acceptance rules for product delivery  

## Workflow  
1. **Delegate prerequisite validation** to the shared atomic skill:  
   [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
2. **Execute sequential processing** in the order `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit` after validation confirms dependencies are met.  
3. **Confirm completion** by inspecting `available_outputs` to ensure all required outputs (e.g., `output:package_unit`) are present before invoking `deliver`.  

## Verification  
- Confirm the reuse reference to `core-formation-prerequisite-validation` was executed successfully.  
- Ensure no `missing_processing_prerequisite` errors occur during critical operations.  
- Verify `output:package_unit` is available and all acceptance rules are satisfied before submission via `deliver`.  

## Constraints / Guardrails  
- Validation must precede any core operation (e.g., `form_core`, `assemble_unit`) that depends on unverified prerequisites.  
- Repeating completed operations (e.g., re-running `form_core`) will scrap the workpiece.  

## Output  
- Validated and sequentially completed outputs (`output:package_unit` and prior steps) meeting product acceptance rules for delivery.
