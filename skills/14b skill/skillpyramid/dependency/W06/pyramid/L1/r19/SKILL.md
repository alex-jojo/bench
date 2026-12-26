---
name: dependency-w06-r19
description: |
  Provisional Skill: Assemble Product-Vela Components with Core Formation Delegation
---

# Assemble Product-Vela Components with Core Formation Delegation

## Purpose
Assemble Product-Vela components by delegating core formation to a reusable atomic operation and executing required assembly steps.

## When to Use
When assembling Product-Vela components requiring `output:form_core` and subsequent assembly steps, ensuring all acceptance rule outputs are completed.

## Inputs / Expected Context
- Starting stock with no prior `output:form_core`
- Sufficient work units (1 unit consumed for core formation)
- Access to `treat_core` (already present in starting_stock)

## Workflow
1. [reuse skill: form-core-output | when: core formation needed | provides: output:form_core]  
2. Execute `activate_joint` at the joint-activation station.  
3. Execute `shape_joint` at the joint-shaping station.  
4. Execute `assemble_unit` at the assembly station.  
5. Verify completion of all required outputs via inspection.  
6. Submit via `finish_work_order` only when all acceptance rule outputs are present.  

## Verification
Check `available_outputs` after processing to confirm `output:form_core`, `output:activate_joint`, `output:shape_joint`, and `output:assemble_unit` are present. Confirm submission status via `finish_work_order`.

## Constraints / Guardrails
- Single-use operation: Repeating `form_core` after completion will scrap the workpiece.
- Requires all outputs in the acceptance rule to be completed for submission.

## Output
Qualified `product-vela` with all required outputs completed.
