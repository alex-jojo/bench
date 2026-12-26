---
name: dependency-w10-r18
description: |
  Product-luma Assembly Workflow with Prerequisite Delegation
---

# Product-luma Assembly Workflow with Prerequisite Delegation  

## Purpose  
Execute product-luma assembly workflow while ensuring foundational core and assembly prerequisites are generated via reuse delegation.  

## When to Use  
When assembling product-luma, where foundational `form_core` and `assemble_unit` outputs are required but not present in starting stock.  

## Inputs / Expected Context  
- Starting stock must not already include `output:form_core` or `output:assemble_unit`  
- No prior processing of these outputs in the current work order  

## Workflow  
1. [reuse skill: core-formation-and-assembly-prerequisites | when: required foundational outputs | provides: form_core + assemble_unit]  
2. Run `treat_core` tool to produce `output:treat_core`  
3. Run `shape_joint` tool to produce `output:shape_joint`  
4. Test whether `tune_unit` and `package_unit` are required predecessors to submission  
5. Avoid repeating operations (e.g., `activate_joint` is already present; reusing it is safe)  

## Verification  
- Confirm `output:treat_core` and `output:shape_joint` are present in `available_outputs` after execution  
- Ensure `output:form_core` and `output:assemble_unit` were generated via reuse delegation  
- Validate that submission via `finish_work_order` succeeds if all required outputs are present  

## Constraints / Guardrails  
- Core prerequisites must be generated via reuse delegation before executing `treat_core` or `shape_joint`  
- Cannot skip or reorder core prerequisite generation within this workflow  
- Only applicable when `form_core` and `assemble_unit` are explicitly required by downstream workflows  

## Output  
- `output:treat_core` (treated core)  
- `output:shape_joint` (shaped joint)  
- `output:form_core` (formed core)  
- `output:assemble_unit` (assembly-station output)
