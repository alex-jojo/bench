---
name: dependency-w11-r16
description: |
  Assemble Unit Prerequisite for Packaging (Delegated to Validation)
---

# Assemble Unit Prerequisite for Packaging

## Purpose  
Ensure `assemble_unit` is completed before executing `package_unit` by delegating prerequisite validation to a shared atomic skill.

## When to Use  
Before attempting `package_unit` when the workpiece lacks `output:assemble_unit` in available outputs.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Target processing step: `package_unit`  
- Known dependency: `output:assemble_unit` is required for `package_unit`  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing package_unit | provides: prerequisite validation]  
   - This will check if `output:assemble_unit` is available in `available_outputs`.  
   - If missing, it will trigger execution of `assemble_unit` (or its prerequisites) to satisfy the dependency.  
2. After validation, proceed with `package_unit` execution.  

## Verification  
- Confirm `output:assemble_unit` is explicitly listed in `available_outputs` after prerequisite validation.  
- Ensure no redundant operations were executed during validation.  

## Constraints / Guardrails  
- Do not execute `package_unit` without first validating `assemble_unit` via the shared skill.  
- Prerequisite validation must occur before any processing step that depends on prior outputs (e.g., `package_unit` requires `assemble_unit`).  

## Output  
A confirmed state where `output:assemble_unit` is available, enabling safe execution of `package_unit` without irreversible failure.
