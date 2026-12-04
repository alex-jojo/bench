---
name: dependency-w11-r10
description: |
  Provisional Skill: **Core-Treatment and Assembly Sequence for Product Delivery** with prerequisite validation
---

# Core-Treatment and Assembly Sequence for Product Delivery

## Purpose  
Complete a sequence of processing steps (treat_core → shape_joint → calibrate_bench → tune_unit → form_core → assemble_unit → package_unit) while ensuring all prerequisites are validated before execution, followed by delivery.

## When to Use  
When executing a product delivery workflow requiring all outputs: `output:treat_core`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:form_core`, `output:assemble_unit`, `output:package_unit`, and `output:activate_joint` (already present in starting_stock).

## Inputs / Expected Context  
- Starting_stock containing `output:activate_joint`  
- Required processing tools: `treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`, `assemble_unit`, `package_unit`  
- Acceptance rule requiring all listed outputs  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing any processing step | provides: prerequisite validation]  
2. Execute processing steps in any valid order (subject to dependencies):  
   - `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit`  
3. Confirm all required outputs are present via inspection.  
4. Submit via `deliver` once all outputs are completed.  

## Verification  
- All required outputs (`treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`, `assemble_unit`, `package_unit`) are explicitly listed in `available_outputs` after inspection.  
- No processing steps are repeated, as prerequisite validation ensures safe execution.  

## Constraints / Guardrails  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before any processing step (e.g., `assemble_unit` requires `form_core`).  

## Output  
A delivered product meeting all acceptance rules with all required outputs completed in valid sequence.
