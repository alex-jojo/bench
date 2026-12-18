---
name: multi-select-pr03-r17
description: |
  Supplier Application Check Applicability Rules with Check A Reuse
---

# Multi-Select PR03 R17: Supplier Application Check Applicability Rules

## Purpose
Determine which checks are applicable for supplier applications based on attribute values, with Check A as an unconditional prerequisite.

## When to Use
When evaluating supplier applications, always execute Check A first. Subsequent checks depend on specific attributes:  
- Check D: `settlement_channel == "platform"`  
- Check E: `data_access != "none"`  
- Check C: `settlement_channel == "direct"`  
- Checks B and F: `onsite_service == true`  

## Inputs / Expected Context
- `settlement_channel` (direct/platform)  
- `data_access` (none/anonymous/personal)  
- `onsite_service` (true/false)  
- `supplier_tier` (standard/premium)  
- `settlement_region` (domestic/overseas)  
- Applicant's name  
- Entity credential name  

## Workflow
1. **Always execute Check A** to verify entity identity:  
   [reuse skill: check-a-entity-identity | when: always | provides: entity name verification]  
2. **Evaluate conditional checks**:  
   - If `settlement_channel == "platform"`, apply Check D  
   - If `data_access != "none"`, apply Check E  
   - If `settlement_channel == "direct"`, apply Check C  
   - If `onsite_service == true`, apply Checks B and F  
3. **Inspect all applicable checks** in any order, collecting findings and evidence IDs.  
4. **Submit report**:  
   - Use `request_changes` if any applicable check has a defective finding  
   - Use `approve` if all applicable checks are consistent  

## Verification
Confirm:  
- Check A is always executed first  
- Conditional checks are applied only when their attributes match  
- All findings are collected from successful inspections  

## Constraints / Guardrails
- **Mandatory**: Check A must be executed unconditionally for all applications  
- **No dependencies**: No attribute can override Check A's requirement  
- **Order-sensitive**: Check A must precede all other checks in the workflow  
- **No skips**: Cannot bypass Check A or any applicable conditional check  

## Output
- List of applicable checks with findings and evidence IDs  
- Final decision: `approve` or `request_changes`
