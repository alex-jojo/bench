---
name: dependency-w02-r04
description: |
  Provisional Skill: Shaping Activated Joints for Target Output (with prerequisite validation)
---

# Shaping Activated Joints for Target Output  

## Purpose  
Delegate prerequisite validation for `shape_joint` execution and complete the work order by generating `output:shape_joint` from pre-existing `output:activate_joint`.  

## When to Use  
When the starting stock contains `output:activate_joint` and `validate-prerequisites` confirms it as a valid input for `shape_joint`.  

## Inputs / Expected Context  
- Starting stock with `output:activate_joint`  
- `validate-prerequisites` skill available to confirm input validity  
- Remaining work units ≥1  

## Workflow  
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation] to confirm `output:activate_joint` is present in `available_outputs` for `shape_joint`  
2. If validation passes, execute `shape_joint` to produce `output:shape_joint`  
3. Use `inspect` to verify `output:shape_joint` is available  
4. Submit via `finish_work_order` once target is met  

## Verification  
Confirm `validate-prerequisites` returns success before executing `shape_joint`, and `inspect` confirms `output:shape_joint` availability.  

## Constraints / Guardrails  
- Requires `validate-prerequisites` execution before `shape_joint`  
- Fails if `output:activate_joint` is missing or validation fails  
- Cannot proceed without valid `available_outputs` for `shape_joint`  

## Output  
`output:shape_joint` generated from validated `output:activate_joint`, satisfying the work order target.
