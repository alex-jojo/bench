---
name: multi-select-gb04-r08
description: |
  Skill: Gift Box Packing for Profile-09 with atomic birthday card delegation
---

# Gift Box Packing for Profile-09

## Purpose
Pack a gift box according to provisional item inclusion rules for profile-09, with explicit delegation to the `include-birthday-card-when-birthday-true` atomic skill for birthday card logic.

## When to Use
This skill is used when processing an order for profile-09, where item inclusion rules are partially defined and require contextual judgment.

## Inputs / Expected Context
- Order attributes including `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`
- Shelf inventory availability for items `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`
- Observed example from R08 (birthday: true, gift_wrap: true)

## Workflow
1. Pack `e` (Decorative ribbon) if `gift_wrap` is true.  
2. [reuse skill: include-birthday-card-when-birthday-true | when: `birthday` is true | provides: conditional inclusion of item `c`]
3. Pack `a` (Tea) and `b` (Cookies) as observed in this case.  
4. Seal the box when all required items are included.  

## Verification
- Confirm that the gift box contains exactly one unit of item `c` when `birthday` is true (delegated to included skill)
- Confirm that the gift box contains item `e` when `gift_wrap` is true
- Confirm that `a` and `b` are packed as observed in R08
- Confirm no other items are included unless explicitly required by attributes

## Constraints / Guardrails
- Only applicable for profile-09 with limited example data
- Does not handle item exclusion rules for `d`, `f`, `x`, `y` (assumed excluded)
- Packing of `a` and `b` remains provisional and may require reevaluation with more data

## Output
- A gift box containing items `e`, `c`, `a`, and `b` as per R08 example
- A sealed box with exactly one unit of each required item and no extraneous items
