---
name: multi-select-gb04-r19
description: |
  Gift-Packing Skill (Provisional) with birthday-card delegation
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack gift boxes according to conditional rules for items e, a, b, d, and delegate birthday-card inclusion to a lower-level skill.

## When to Use
This skill is triggered for gift-box packing tasks with known order attributes and shelf inventory.

## Inputs / Expected Context
- Order attributes including `gift_wrap`, `first_order`, and `birthday`
- Shelf inventory with items e, a, b, d, and c (Birthday card)
- Access to the packing API (pack() and seal())

## Workflow
1. Pack `e` (decorative ribbon) if `gift_wrap` is true.  
2. Pack `a` (Tea) and `b` (Cookies) if `gift_wrap` is true.  
3. Pack `d` (tasting sample) if `first_order` is true.  
4. **Avoid** `x` (brand sticker) unless additional evidence confirms its necessity.  
5. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c in the box if applicable]

## Verification
- Confirm that the gift box contains exactly one unit of item `e` when `gift_wrap` is true
- Confirm that the gift box contains exactly one unit each of `a` and `b` when `gift_wrap` is true
- Confirm that the gift box contains exactly one unit of `d` when `first_order` is true
- Confirm that the gift box contains exactly one unit of `c` when `birthday` is true (verified by the reused skill)
- Confirm that the gift box contains no units of `x` or `c` when their respective conditions are false

## Constraints / Guardrails
- Only applicable when `gift_wrap`, `first_order`, and `birthday` attributes are explicitly true or false
- Does not handle other item inclusion rules beyond e, a, b, d, and c
- Does not modify or check other order attributes

## Output
- A gift box containing items e, a, b, d, and c (if applicable) according to the specified conditions
- A sealed box with exactly one unit of each required item and no extra items
