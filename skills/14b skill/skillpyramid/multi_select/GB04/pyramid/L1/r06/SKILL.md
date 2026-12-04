---
name: multi-select-gb04-r06
description: |
  Gift-Packing Skill for Profile-29 (Trajectory R06) with reused birthday-card logic
---

# Gift-Packing Skill for Profile-29 (Trajectory R06)

## Purpose
Pack gift items according to order attributes while delegating birthday-card inclusion to a shared atomic skill.

## When to Use
This skill is triggered for Profile-29 orders with trajectory R06, where specific item inclusion rules apply.

## Inputs / Expected Context
- Order attributes including `birthday`, `first_order`, `gift_wrap`, `courier`
- Shelf inventory availability for items b, c, f, e, x, y, d
- Task observation with box state and calls_left

## Workflow
1. **Pack required items**:
   - [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c]
   - Test inclusion of `b` (Cookies) and `f` (cushioning) under `first_order` and `courier` conditions (both true in R06). 
2. **Seal only when**:  
   - The box contains exactly one unit of every required item (no extras).  
   - No unneeded items are present (e.g., `e`, `x`, `y`, `d` in this case).  

## Verification
- Confirm that the reuse reference ensures item `c` is included when `birthday` is true (per shared skill)
- Confirm that the box contains exactly one unit of every required item (no extras) and no unneeded items

## Constraints / Guardrails
- Only applicable for Profile-29 trajectory R06
- Delegates birthday-card logic to `include-birthday-card-when-birthday-true` skill
- Does not handle other item inclusion rules beyond what's explicitly defined

## Output
- A gift box containing item `c` (if `birthday` is true) plus other items as per R06 rules
- Task success when box matches required items exactly
